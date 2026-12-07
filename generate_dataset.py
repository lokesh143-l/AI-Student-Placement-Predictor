import pandas as pd
import numpy as np
import os

np.random.seed(42)

number_of_students = 1000

data = {
"CGPA": np.random.uniform(5.0, 10.0, number_of_students),
"Programming_Skills": np.random.randint(20, 101, number_of_students),
"Aptitude": np.random.randint(20, 101, number_of_students),
"Communication": np.random.randint(20, 101, number_of_students),
"Technical_Skills": np.random.randint(20, 101, number_of_students),
"Projects": np.random.randint(0, 6, number_of_students),
"Internships": np.random.randint(0, 4, number_of_students)
}

df = pd.DataFrame(data)

score = (
df["CGPA"] * 8 +
df["Programming_Skills"] * 0.20 +
df["Aptitude"] * 0.15 +
df["Communication"] * 0.10 +
df["Technical_Skills"] * 0.20 +
df["Projects"] * 2 +
df["Internships"] * 2
)

df["Placement_Readiness"] = (
score >= 75
).astype(int)

os.makedirs("dataset", exist_ok=True)

df.to_csv("dataset/student_data.csv", index=False)

print("Dataset generated successfully!")
print(df.head())
print("\nDataset shape:", df.shape)
print("\nReadiness distribution:")
print(df["Placement_Readiness"].value_counts())
