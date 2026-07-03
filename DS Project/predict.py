import pickle

# Load trained ML model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)


def predict_risk(text):
    """
    Predict contract risk using trained ML model.
    """

    prediction = model.predict([text])

    return prediction[0]