import pandas as pd
df = pd.read_csv("people-100.py.csv")

print("First 5 rows:")
print(df.head())

print("\nDataset info:")
print(df.info())

df = df.drop(columns=["Unnamed: 9"])

print("\nMissing values:")
print(df.isnull().sum())

df["First Name"] = df["First Name"].fillna("Unknown")

df = df.drop_duplicates()

df["Date of birth"] = pd.to_datetime(df["Date of birth"], errors="coerce")

print("\nGender distribution:")
print(df["Sex"].value_counts())

print("\nTop 5 Job Titles:")
print(df["Job Title"].value_counts().head())

df["Age"] = 2026 - df["Date of birth"].dt.year
print("\nAverage Age:")
print(df["Age"].mean())

df.to_csv("cleaned_people_100.csv", index=False)

print("\nCleaned dataset saved successfully!")
import matplotlib.pyplot as plt
import seaborn as sns
plt.figure(figsize=(6,4))
df["Sex"].value_counts().plot(kind="bar", color=["skyblue", "pink"])
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()
plt.figure(figsize=(8,5))
df["Job Title"].value_counts().head(5).plot(kind="barh", color="orange")
plt.title("Top 5 Job Titles")
plt.xlabel("Count")
plt.ylabel("Job Title")
plt.show()
plt.figure(figsize=(7,5))
sns.histplot(df["Age"], bins=10, kde=True, color="green")
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()
plt.figure(figsize=(6,4))
sns.boxplot(x="Sex", y="Age", data=df)
plt.title("Age vs Gender")
plt.show()