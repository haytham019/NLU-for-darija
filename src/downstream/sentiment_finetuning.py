import gc 
import os 
import numpy as np
import torch 
import json
from transformers import (AutoTokenizer,
    AutoModelForSequenceClassification , 
    DataCollatorWithPadding ,
    Trainer ,
    TrainingArguments,
    set_seed
)
from datasets import load_dataset
from src.logger import logging 
from constants import (LABEL2ID , ID2LABEL)
from configs.sentiment_finetuner_config import SentimentFineTuneConfig 
from sklearn.metrics import accuracy_score , f1_score , recall_score , precision_score

class SentimentFineTuner: 
    def __init__(self , c: SentimentFineTuneConfig): 
        self.c = c 

    @staticmethod 
    def _compute_metrics(eval_pred): 
        logits , labels = eval_pred 
        preds = np.argmax(logits , axis=-1)
        return {
            "accuracy": accuracy_score(labels , preds) ,
            "recall": recall_score(labels , preds , average='macro') ,
            "f1_macro": f1_score(labels , preds , average='macro') ,
            "precision": precision_score(labels , preds , average="macro")
        }
    def _load_data(self , tok): 
        c = self.c 
        text , target = c.text_name , c.target_name
        ds = load_dataset(
            "csv" ,
            data_files={
                "train": c.train_file_path ,
                "validation": c.validation_file_path ,
                "test": c.test_file_path
            }
        )
        ds = ds.filter(lambda x: isinstance(x[text] , str) and x[text].strip() != "" and x[target] is not None)
        def prep(batch): 
            out = tok(batch[text] , **c.tokenizer_args)
            out["labels"] = [int(y) for y in batch[target]]
            return out 
        return ds.map(prep , batched=True , remove_columns=ds['train'].column_names)

    def initiate(self , model_path: str , run_name: str , seed: int = 42):
        c = self.c 
        logging.info(f"Fine-tuning starts | run={run_name} | model={model_path} | seed={seed}") 
        tok = AutoTokenizer.from_pretrained(model_path)
        ds = self._load_data(tok)

        set_seed(seed)
        model = AutoModelForSequenceClassification.from_pretrained(
            model_path ,
            num_labels=len(LABEL2ID) ,
            label2id=LABEL2ID ,
            id2label=ID2LABEL
        ) 
        run_dir = os.path.join(c.output_dir , run_name)
        args = TrainingArguments(output_dir=run_dir , seed=seed , **c.training_args)

        trainer = Trainer(
            model ,
            args=args ,
            data_collator=DataCollatorWithPadding(tok) ,
            train_dataset=ds['train'] ,
            eval_dataset=ds['validation'] ,
            compute_metrics=self._compute_metrics
        )
        trainer.train()

        ## TEsting 
        pred = trainer.predict(ds['test'])
        y_true = pred.label_ids 
        y_pred = np.argmax(pred.predictions , axis=-1)
        names = [ID2LABEL[i] for i in range(len(ID2LABEL))]

        results = {
            "run_name": run_name,
            "model_path": model_path,
            "seed": seed,
            "test_accuracy": float(accuracy_score(y_true, y_pred)),
            "test_f1_macro": float(f1_score(y_true, y_pred, average="macro")),
            "test_recall_macro": float(recall_score(y_true , y_pred , average="macro")) ,
            "test_precision_macro": float(precision_score(y_true , y_pred , average="macro"))
        }
        logging.info(f"{run_name} | acc={results['test_accuracy']:.4f} "
                     f"| f1_macro={results['test_f1_macro']:.4f}")

        os.makedirs(c.results_dir, exist_ok=True)
        with open(os.path.join(c.results_dir, f"{run_name}.json"), "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)

        trainer.save_model(os.path.join(run_dir, "best"))
        tok.save_pretrained(os.path.join(run_dir, "best"))

        del trainer, model
        gc.collect()
        torch.cuda.empty_cache()

        logging.info("Fine-tuning completed successfully!")
        return results
