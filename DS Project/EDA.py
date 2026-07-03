# ==========================================
# IMPORT LIBRARIES
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# ==========================================
# LOAD DATASET
# ==========================================

df = pd.read_csv("contracts_dataset.csv")

print("=" * 60)
print("First 5 Rows")
print("=" * 60)
print(df.head())

# ==========================================
# DATASET SHAPE
# ==========================================

print("\n" + "=" * 60)
print("Dataset Shape")
print("=" * 60)

print(df.shape)

# ==========================================
# COLUMN NAMES
# ==========================================

print("\n" + "=" * 60)
print("Column Names")
print("=" * 60)

print(df.columns)

# ==========================================
# DATASET INFORMATION
# ==========================================

print("\n" + "=" * 60)
print("Dataset Information")
print("=" * 60)

print(df.info())

# ==========================================
# MISSING VALUES
# ==========================================

print("\n" + "=" * 60)
print("Missing Values")
print("=" * 60)

print(df.isnull().sum())

# ==========================================
# DUPLICATE VALUES
# ==========================================

print("\n" + "=" * 60)
print("Duplicate Rows")
print("=" * 60)

print(df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# ==========================================
# STATISTICS
# ==========================================

print("\n" + "=" * 60)
print("Statistical Summary")
print("=" * 60)

print(df.describe())

# ==========================================
# RISK LABEL DISTRIBUTION
# ==========================================

print("\n" + "=" * 60)
print("Risk Label Count")
print("=" * 60)

print(df["risk_label"].value_counts())

plt.figure(figsize=(6,5))

sns.countplot(
    data=df,
    x="risk_label"
)

plt.title("Risk Label Distribution")

plt.show()

# ==========================================
# CONTRACT TYPE
# ==========================================

plt.figure(figsize=(10,6))

sns.countplot(
    data=df,
    y="contract_type",
    order=df["contract_type"].value_counts().index
)

plt.title("Contract Type Distribution")

plt.show()

# ==========================================
# CLAUSE TYPE
# ==========================================

plt.figure(figsize=(12,8))

sns.countplot(
    data=df,
    y="clause_type",
    order=df["clause_type"].value_counts().index
)

plt.title("Clause Type Distribution")

plt.show()

# ==========================================
# RISK SCORE
# ==========================================

plt.figure(figsize=(8,5))

sns.histplot(
    data=df,
    x="risk_score",
    bins=20,
    kde=True
)

plt.title("Risk Score Distribution")

plt.show()

# ==========================================
# CLAUSE LENGTH
# ==========================================

df["Clause_Length"] = df["clause_text"].apply(len)

print("\n" + "=" * 60)
print("Clause Length Statistics")
print("=" * 60)

print(df["Clause_Length"].describe())

plt.figure(figsize=(8,5))

sns.histplot(
    data=df,
    x="Clause_Length",
    bins=30,
    kde=True
)

plt.title("Clause Length Distribution")

plt.show()

# ==========================================
# WORD CLOUD
# ==========================================

text = " ".join(df["clause_text"])

wordcloud = WordCloud(
    width=1000,
    height=500,
    background_color="white"
).generate(text)

plt.figure(figsize=(15,7))

plt.imshow(wordcloud)

plt.axis("off")

plt.title("Most Frequent Words")

plt.show()

# ==========================================
# CORRELATION
# ==========================================

numeric_data = df.select_dtypes(include=["number"])

plt.figure(figsize=(6,5))

sns.heatmap(
    numeric_data.corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.show()

# ==========================================
# SAVE CLEAN DATASET
# ==========================================

df.to_csv("clean_contracts.csv", index=False)

print("\nClean Dataset Saved Successfully!")