import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

df = pd.read_csv("Training.csv")

X = df.drop("prognosis", axis=1)
y = df["prognosis"]

encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y_encoded)

joblib.dump(model, "app/ml/model.joblib")
joblib.dump(encoder, "app/ml/encoder.joblib")
joblib.dump(list(X.columns), "app/ml/symptoms_list.joblib")

print("Model trained and saved successfully")
print(f"Total diseases: {len(encoder.classes_)}")
print(f"Total symptoms: {len(X.columns)}")