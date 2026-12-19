from dataclasses import dataclass , field 
from constants import (
    DATA_TWIFIL_TRAIN_FILE_NAME , 
    DATA_TWIFIL_TEST_FILE_NAME , 
    DATA_TWIFIL_VALIDATION_FILE_NAME ,
    SENTIMENT_OUTPUT_DIR , 
    SENTIMENT_RESULTS_DIR
) 

@dataclass 
class SentimentFineTuneConfig: 
    train_file_path: str = DATA_TWIFIL_TRAIN_FILE_NAME 
    validation_file_path: str = DATA_TWIFIL_VALIDATION_FILE_NAME 
    test_file_path: str = DATA_TWIFIL_TEST_FILE_NAME 
    text_name: str = "Post"
    target_name: str = "Polarity Class" 
    output_dir: str = SENTIMENT_OUTPUT_DIR 
    results_dir: str = SENTIMENT_RESULTS_DIR 

    tokenizer_args: dict = field(default_factory=lambda: {
        "truncation": True ,
        "max_length": 128
    })

    training_args: dict = field(default_factory=lambda: {
    # Training
    "per_device_train_batch_size": 32,
    "per_device_eval_batch_size": 64,
    "gradient_accumulation_steps": 1,
    "num_train_epochs": 7,

    # Optimization
    "learning_rate": 2e-5,
    "weight_decay": 0.01,
    "warmup_steps": 0.06,
    "lr_scheduler_type": "linear",
    "optim": "adamw_torch",
    "max_grad_norm": 1.0,

    "eval_strategy": "epoch",
    "save_strategy": "epoch",
    "save_total_limit": 2,
    "load_best_model_at_end": True,
    "metric_for_best_model": "f1_macro",
    "greater_is_better": True,

    # Performance
    "bf16": True,
    "fp16": False,
    "tf32": True,

    # Logging
    "logging_strategy": "steps",
    "logging_steps": 50,
    "report_to": "none",


    # Other
    "dataloader_num_workers": 4,
    "dataloader_pin_memory": True,
})