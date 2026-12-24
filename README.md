# NLU for Darija: does more pretraining help DziriBERT?

We adapt [DziriBERT](https://huggingface.co/alger-ia/dziribert) to Algerian YouTube comments (domain-adaptive pretraining, DAPT), then test if it gets better at sentiment analysis on [Twifil](https://huggingface.co/datasets/arbml/Twifil).

NLP term project, Department of Computer Science, Ferhat Abbas University Setif 1, December 2026.

## Results

Test set: 495 tweets, 3 classes. DziriBERT scores are the mean ± standard deviation over 5 seeds (42 to 46).

| System | Accuracy | Macro-F1 |
|---|---|---|
| Most frequent class | 51.9 | 22.8 |
| TF-IDF + logistic regression | 67.9 | 62.4 |
| DziriBERT | 73.0 ± 1.0 | 66.5 ± 1.0 |
| DziriBERT + DAPT | 73.7 ± 1.3 | 67.7 ± 2.0 |

- DAPT lowers perplexity on our validation comments from 129.7 to 43.5.
- The gain on sentiment is small and **not statistically significant** (paired t-test on macro-F1, p = 0.31).

## Project structure

```
run_dapt.py         step 1: adapt DziriBERT to the comments
run_sentiment.py    step 2: fine-tune both models with 5 seeds
baseline.py         simple baselines (most frequent class, TF-IDF)
configs/            settings for every step
constants/          paths, labels, seed
src/dadapt/         comments: ingestion, cleaning, splitting, DAPT
src/downstream/     Twifil: ingestion, cleaning, splitting, fine-tuning
utils/              text cleaning and YAML loader
```

## Setup

You need Python 3.12 or newer, and an NVIDIA GPU that supports bf16 (we used an RTX 5060 Ti, 16 GB).

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

On Windows, install PyTorch with CUDA from [pytorch.org](https://pytorch.org) first.

## Data

**Twifil** is public. Download it, then clean and split it:

```
python -m src.downstream.twifil_ingestion
python -c "from src.downstream.twifil_cleaner import TwifilCleaner; from configs.twifil_cleaner_config import TwifilCleanerConfig; TwifilCleaner(TwifilCleanerConfig()).initiate()"
python -c "from src.downstream.twifil_splitter import TwifilSplitter; from configs.twifil_splitter_config import TwifilSplitterConfig; TwifilSplitter(TwifilSplitterConfig()).initiate()"
```

This gives the same test set as in our report. The training/validation split was made without a fixed seed, so it will be slightly different from ours.

**The YouTube comments** (128,437 after cleaning) are not published, to protect the users. To run DAPT on your own text, create `train.csv` and `validation.csv` in `data/splitted/`, with one column named `text`.

## Run

```
python baseline.py         # a few minutes, no GPU needed
python run_dapt.py         # about 1 hour
python run_sentiment.py    # 10 runs, 11 to 14 minutes each
```

Scores are saved in `results/`, one JSON file per run. `run_sentiment.py` needs the adapted model from `run_dapt.py`.

## Authors

Haithem Berchi and Khaled Salah-Eddine Bouakaz. Group members: Wail Khaireddine and Sami Chergui.

See [LICENSE](LICENSE) for the terms of use.