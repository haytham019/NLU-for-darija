from transformers import (
    AutoTokenizer , 
    AutoModelForMaskedLM ,
    DataCollatorForLanguageModeling, 
    Trainer ,
    TrainingArguments,
    set_seed
) 
from datasets import load_dataset 
from src.logger import logging 
import math 

class DAPTTrainer: 
    """ This class is used to post train dziriBERT model """
    def __init__(self , cf: dict) -> None: 
        self.cf = cf 
    
    def run(self): 
        logging.info("Start running the trainer")
        ## Prepare data 
        d = self.cf['data']
        text_col = d['text_column']
        ## Prepare the tokenizer and the model
        tokenizer = AutoTokenizer.from_pretrained(self.cf['model']['name'])
        model = AutoModelForMaskedLM.from_pretrained(self.cf['model']['name'])
        ## Load the dataset 
        ds = load_dataset("csv" , data_files={
            "train": d["train_path"] ,
            "validation": d["validation_path"]
        }) 

        ## Tokenize the dataset 
        ds = ds.filter(
            lambda x: isinstance(x[text_col] , str) and x[text_col].strip() != "" 
        ) 

        ds = ds.map(
            lambda b: tokenizer(b[text_col] , **self.cf["tokenizer_args"]) ,
            batched=True ,
            remove_columns=ds["train"].column_names
        ) 

        ## Preparing the data collator 
        collator = DataCollatorForLanguageModeling(tokenizer , **self.cf['collator_args'])
        args = TrainingArguments(**self.cf["training_args"])

        trainer = Trainer(
            model=model ,
            args=args ,
            data_collator=collator ,
            train_dataset=ds['train'] ,
            eval_dataset=ds['validation']
        ) 
        set_seed(42)
        base_loss = trainer.evaluate()["eval_loss"]
        print(f"Base Perplexity: {math.exp(base_loss):.2f}")
        logging.info(f"Base Perplexity: {math.exp(base_loss):.2f}")
        logging.info(f"Entering training block")
        trainer.train()
        logging.info(f"Exit training block") 
        set_seed(42)
        adapted_loss = trainer.evaluate()["eval_loss"]
        print(f"Adapted perplexity: {math.exp(adapted_loss):.2f}")
        logging.info(f"Perplexity after domain adaption: {math.exp(adapted_loss):.2f}")
        trainer.save_model(self.cf["training_args"]["output_dir"])
        tokenizer.save_pretrained(self.cf["training_args"]["output_dir"])
        logging.info("Model and tokenizer have been saved")