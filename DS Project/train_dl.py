# ==========================================
# IMPORT LIBRARIES
# ==========================================

import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report

from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout

# ==========================================
# LOAD DATASET
# ==========================================

df = pd.read_csv("contracts_dataset.csv")

# Keep only required columns
df = df[["clause_text", "risk_label"]]

# Remove missing values
df = df.dropna()

print("Dataset Shape :", df.shape)

# ==========================================
# INPUT AND OUTPUT
# ==========================================

X = df["clause_text"]

y = df["risk_label"]

# ==========================================
# ENCODE LABELS
# ==========================================

encoder = LabelEncoder()

y = encoder.fit_transform(y)

print("\nClasses")

print(encoder.classes_)

# Save Label Encoder

with open("label_encoder.pkl","wb") as f:
    pickle.dump(encoder,f)

# ==========================================
# TOKENIZATION
# ==========================================

max_words = 10000

tokenizer = Tokenizer(num_words=max_words)

tokenizer.fit_on_texts(X)

X = tokenizer.texts_to_sequences(X)

# Save Tokenizer

with open("tokenizer.pkl","wb") as f:
    pickle.dump(tokenizer,f)

# ==========================================
# PADDING
# ==========================================

max_length = 100

X = pad_sequences(
    X,
    maxlen=max_length,
    padding="post"
)

# ==========================================
# TRAIN TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y

)

print("\nTraining Samples :", len(X_train))
print("Testing Samples :", len(X_test))

# ==========================================
# BUILD LSTM MODEL
# ==========================================

model = Sequential()

model.add(
    Embedding(
        input_dim=max_words,
        output_dim=128,
        input_length=max_length
    )
)

model.add(
    LSTM(64)
)

model.add(
    Dropout(0.5)
)

model.add(
    Dense(
        32,
        activation="relu"
    )
)

model.add(
    Dense(
        len(encoder.classes_),
        activation="softmax"
    )
)

# ==========================================
# COMPILE MODEL
# ==========================================

model.compile(

    optimizer="adam",

    loss="sparse_categorical_crossentropy",

    metrics=["accuracy"]

)

print("\n")

model.summary()

# ==========================================
# TRAIN MODEL
# ==========================================

history = model.fit(

    X_train,

    y_train,

    epochs=5,

    batch_size=32,

    validation_split=0.2

)

# ==========================================
# TEST MODEL
# ==========================================

loss, accuracy = model.evaluate(

    X_test,

    y_test

)

print("\nTest Accuracy :", accuracy)

# ==========================================
# PREDICTION
# ==========================================

predictions = model.predict(X_test)

predictions = np.argmax(predictions,axis=1)

print("\nClassification Report\n")

print(

    classification_report(

        y_test,

        predictions,

        target_names=encoder.classes_

    )

)

# ==========================================
# SAVE MODEL
# ==========================================

model.save("lstm_model.keras")

print("\nLSTM Model Saved Successfully")

print("\nTokenizer Saved")

print("\nLabel Encoder Saved")