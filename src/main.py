
import os
from data_preprocessing import load_and_preprocess_data
from train_model import load_preprocessed_data, train_and_save_model
from predict import predict_email

def main():
    """
    Main function to run the Phishing Detector application.
    """
    print("Welcome to the Phishing Detector!")

    # --- Data Preprocessing Step ---
    data_dir = 'data'
    preprocessed_file = os.path.join(data_dir, 'preprocessed_phishing_emails.csv')

    print("\n--- Step 1: Data Preprocessing ---")
    if os.path.exists(preprocessed_file):
        choice = input(f"Found preprocessed data at '{preprocessed_file}'.\nDo you want to use it or re-process the raw data? (use/re-process): ").lower()
        if choice == 're-process':
            processed_df = load_and_preprocess_data(data_dir)
            if processed_df is not None:
                processed_df.to_csv(preprocessed_file, index=False)
                print(f"Preprocessed data saved to {preprocessed_file}")
        else:
            print("Using existing preprocessed data.")
    else:
        print("No preprocessed data found. Starting raw data processing...")
        processed_df = load_and_preprocess_data(data_dir)
        if processed_df is not None:
            processed_df.to_csv(preprocessed_file, index=False)
            print(f"Preprocessed data saved to {preprocessed_file}")

    # --- Model Training Step ---
    model_dir = 'models'
    model_path = os.path.join(model_dir, 'phishing_model.joblib')

    print("\n--- Step 2: Model Training ---")
    if os.path.exists(model_path):
        choice = input(f"Found a trained model at '{model_path}'.\nDo you want to use it or train a new one? (use/train): ").lower()
        if choice == 'train':
            df = load_preprocessed_data(preprocessed_file)
            if df is not None:
                train_and_save_model(df, model_dir)
        else:
            print("Using existing trained model.")
    else:
        print("No trained model found. Starting model training...")
        df = load_preprocessed_data(preprocessed_file)
        if df is not None:
            train_and_save_model(df, model_dir)
            
    # --- Model Selection Step ---
    print("\n--- Step 3: Model Selection ---")
    available_models = [f for f in os.listdir(model_dir) if f.endswith('.joblib') and 'vectorizer' not in f]
    
    if not available_models:
        print("No models found. Please train a model first.")
        return

    if len(available_models) == 1:
        selected_model = available_models[0]
        print(f"Automatically selected model: {selected_model}")
    else:
        print("Available models:")
        for i, model_name in enumerate(available_models):
            print(f"{i + 1}: {model_name}")
        
        while True:
            try:
                choice = int(input("Please select a model by number: ")) - 1
                if 0 <= choice < len(available_models):
                    selected_model = available_models[choice]
                    break
                else:
                    print("Invalid choice. Please try again.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    print(f"Using model: {selected_model}")


    # --- Prediction Step ---
    print("\n--- Step 4: Predict Email ---")
    print("Enter the email text you want to analyze. Type 'quit' to exit.")

    model_path = os.path.join(model_dir, selected_model)
    vectorizer_path = os.path.join(model_dir, 'tfidf_vectorizer.joblib') # Assuming this is the name

    while True:
        email_text = input("\nPaste your email here:\n")
        if email_text.lower() == 'quit':
            break
        
        prediction = predict_email(email_text, model_path, vectorizer_path)
        print(f"\n{prediction}")

if __name__ == "__main__":
    main()
