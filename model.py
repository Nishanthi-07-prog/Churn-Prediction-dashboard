import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict
from sklearn.metrics import classification_report, accuracy_score, roc_auc_score

df = pd.read_csv("churn.csv")
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce").fillna(0)

X = pd.get_dummies(df.drop(columns=["customerID","Churn"]),
                   drop_first=True)
y = (df["Churn"] == "Yes").astype(int)

model = LogisticRegression(max_iter=5000)
p = cross_val_predict(model, X, y, cv=5,
                      method="predict_proba")[:,1]
print(classification_report(y, p > 0.5))
print("Accuracy:", round(accuracy_score(y, p > 0.5), 3))
print("ROC-AUC:", round(roc_auc_score(y, p), 3))
print("Baseline (always predict No):", round(1 - y.mean(), 3))

df["Churn_Probability"] = p.round(3)
df["Risk"] = pd.cut(p, [-0.01,0.4,0.7,1],
                    labels=["Low","Medium","High"])
df.to_csv("churn_scored.csv", index=False)