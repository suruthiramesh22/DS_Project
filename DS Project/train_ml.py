import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import pickle

# ==========================
# Load CSV Dataset
# ==========================
df = pd.read_csv("contracts_dataset.csv")

# Display first 1000 rows
print(df.head(1000))

# Display column names
print(df.columns)

# Remove missing values
df = df.dropna()

# ==========================
# Features and Target
# ==========================
X = df["clause_text"]
y = df["risk_label"]

# ==========================
# Split Dataset
# ==========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ==========================
# ML Pipeline
# ==========================
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
))
])

# ==========================
# Train Model
# ==========================
model.fit(X_train, y_train)

# ==========================
# Prediction
# ==========================
predictions = model.predict(X_test)

# ==========================
# Evaluation
# ==========================
print("\nClassification Report\n")
print(classification_report(y_test, predictions))

# ==========================
# Save Model
# ==========================
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("\nModel Saved Successfully!")