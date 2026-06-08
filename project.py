import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("student_performance_dataset.csv")

# Display first rows
print(df.head())

# Check missing values
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Math_Score"] = df["Math_Score"].fillna(df["Math_Score"].mean())
df["Reading_Score"] = df["Reading_Score"].fillna(df["Reading_Score"].mean())

# Save cleaned dataset
df.to_csv("cleaned_student_dataset.csv", index=False)

# Visualization
plt.figure(figsize=(8,5))
sns.histplot(df["Math_Score"], kde=True)
plt.title("Math Score Distribution")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

print("Project Completed Successfully")
