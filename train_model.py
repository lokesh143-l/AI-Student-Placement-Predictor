import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
accuracy_score,
classification_report,
confusion_matrix
)

df = pd.read_csv("dataset/student_data.csv")

X = df.drop("Placement_Readiness", axis=1)

y = df["Placement_Readiness"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.20,random_state=42,stratify=y)

model = RandomForestClassifier(
n_estimators=100,
random_state=42,
class_weight="balanced"
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Model Training Completed!")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

os.makedirs("model", exist_ok=True)

joblib.dump(
{
"model": model,
"features": list(X.columns)
},
"model/placement_model.pkl"
)

print("\nModel saved successfully!")