import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

def load_preprocessed_data(filepath):
    """
    Loads the preprocessed data from the specified CSV file.
    """
    print(f"Loading preprocessed data from {filepath}...")
    df = pd.read_csv(filepath)
    print("Data loaded successfully.")
    return df

def train_and_save_model(df, model_dir='models'):
    """
    Trains the model, evaluates it, and saves the trained model and vectorizer.
    """
    print("Starting model training process...")

    # Handle potential missing values in 'cleaned_text'
    df['cleaned_text'] = df['cleaned_text'].fillna('')

    # Define features (X) and target (y)
    X = df['cleaned_text']
    y = df['Email Type']

    # Split data into training and testing sets
    print("Splitting data into training and testing sets...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    print(f"Training set size: {len(X_train)}, Testing set size: {len(X_test)}")

    # Vectorize text data using TF-IDF
    print("Vectorizing text data...")
    vectorizer = TfidfVectorizer(max_features=5000)
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)
    print("Vectorization complete.")

    # Train a Logistic Regression model
    print("Training the Logistic Regression model...")
    model = LogisticRegression(random_state=42)
    model.fit(X_train_tfidf, y_train)
    print("Model training complete.")

    # Evaluate the model
    print("Evaluating the model...")
    y_pred = model.predict(X_test_tfidf)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Accuracy: {accuracy:.4f}")
    print("Classification Report:")
    print(classification_report(y_test, y_pred))

    # Save the model and the vectorizer
    if not os.path.exists(model_dir):
        os.makedirs(model_dir)
        print(f"Created directory: {model_dir}")

    model_path = os.path.join(model_dir, 'phishing_model.joblib')
    vectorizer_path = os.path.join(model_dir, 'tfidf_vectorizer.joblib')

    print(f"Saving model to {model_path}...")
    joblib.dump(model, model_path)
    print(f"Saving vectorizer to {vectorizer_path}...")
    joblib.dump(vectorizer, vectorizer_path)
    print("Model and vectorizer saved successfully.")

if __name__ == "__main__":
    # Define the path to the preprocessed data
    # Assumes the script is run from the root of the project directory
    preprocessed_data_path = os.path.join('data', 'preprocessed_phishing_emails.csv')
    # Load the data
    df = load_preprocessed_data(preprocessed_data_path)
    # Train the model if the data is loaded
    if df is not None:
        train_and_save_model(df)
