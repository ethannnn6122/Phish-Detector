import joblib
import os
from data_preprocessing import preprocess_text # Import the preprocess_text function

def predict_email(email_text, model_path, vectorizer_path):
    """
    Predicts whether an email is phishing or safe.
    """
    # Load the trained model and vectorizer
    if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
        return "Error: Model or vectorizer not found. Please ensure the paths are correct."

    model = joblib.load(model_path)
    vectorizer = joblib.load(vectorizer_path)

    # Preprocess the input email text
    cleaned_text = preprocess_text(email_text)

    # Vectorize the cleaned text
    text_tfidf = vectorizer.transform([cleaned_text])

    # Predict the class
    prediction = model.predict(text_tfidf)
    prediction_proba = model.predict_proba(text_tfidf)

    # Return the prediction and confidence
    confidence = prediction_proba[0][1] if prediction[0] == 'Phishing Email' else prediction_proba[0][0]
    return f"Prediction: {prediction[0]} (Confidence: {confidence:.2f})"
