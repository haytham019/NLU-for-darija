"""TF-IDF + logistic regression on the same Twifil splits. Run from the repo root: python baseline.py"""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, classification_report
from sklearn.pipeline import make_pipeline
import sys
D = (sys.argv[1] if len(sys.argv) > 1 else "data/twifil/splitted") + "/"
X, Y = {}, {}
for s in ["train", "validation", "test"]:
    d = pd.read_csv(D + s + ".csv")
    d = d[d.Post.fillna("").str.strip() != ""]
    X[s], Y[s] = d.Post, d["Polarity Class"].astype(int)
def show(name, m, s="test"):
    p = m.predict(X[s])
    print(f"{name:32s} {s:10s} acc {100*accuracy_score(Y[s],p):.1f}  P {100*precision_score(Y[s],p,average='macro',zero_division=0):.1f}"
          f"  R {100*recall_score(Y[s],p,average='macro'):.1f}  F1 {100*f1_score(Y[s],p,average='macro'):.1f}")
    return p
show("majority class", DummyClassifier(strategy="most_frequent").fit(X["train"], Y["train"]))
best = None
# character n-grams (2-5); the only tuned values are C and class weighting, chosen on validation
for C in [0.3, 1, 3, 10, 30]:
    for w in [None, "balanced"]:
        m = make_pipeline(TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), min_df=2, sublinear_tf=True),
                          LogisticRegression(C=C, class_weight=w, max_iter=3000)).fit(X["train"], Y["train"])
        f = f1_score(Y["validation"], m.predict(X["validation"]), average="macro")
        print(f"  C={C} weight={w}: validation macro-F1 {100*f:.1f}")
        if best is None or f > best[0]: best = (f, C, w, m)
print("chosen on validation: C =", best[1], "class_weight =", best[2])
p = show("TF-IDF + logistic regression", best[3])
print(classification_report(Y["test"], p, target_names=["Negative", "Positive", "Neutral"], digits=3))
