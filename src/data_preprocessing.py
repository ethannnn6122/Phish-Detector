import os
import zipfile
import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# Download NLTK data (if not already downloaded)
try:
    nltk.data.find('corpora/stopwords')
except nltk.downloader.DownloadError:
    nltk.download('stopwords')

# Initialize tools once to save time
stemmer = PorterStemmer()
stopwords_set = set(stopwords.words('english'))

def preprocess_text(text):
    """
    Cleans and preprocesses text data.
    """
    if not isinstance(text, str):
        return ""
    text = text.lower()  # Convert to lowercase
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)  # Remove URLs
    text = re.sub(r'\@\w+|\#', '', text)  # Remove mentions and hashtags
    text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
    text = re.sub(r'\d+', '', text)  # Remove numbers
    tokens = text.split()  # Tokenize
    tokens = [word for word in tokens if word not in stopwords_set]  # Remove stopwords
    tokens = [stemmer.stem(word) for word in tokens]  # Stemming
    return " ".join(tokens)

def extract_features(df):
    """
    Extracts features from the email data.
    """
    print("Starting feature extraction...")
    
    # Ensure 'Email Text' is string type to avoid errors with .str accessor
    df['Email Text'] = df['Email Text'].astype(str)
    
    # Vectorized feature extraction
    df['email_length'] = df['Email Text'].str.len()
    df['num_urls'] = df['Email Text'].str.findall(r'http\S+|www\S+').str.len()
    
    # Apply the cleaning function
    print("Preprocessing text... (this may take a while)")
    df['cleaned_text'] = df['Email Text'].apply(preprocess_text)
    
    print("Feature extraction complete.")
    return df

def load_and_preprocess_data(data_dir='data'):
    """
    Loads the dataset, unzips it if necessary, and performs preprocessing.
    """
    zip_path = os.path.join(data_dir, 'phishingemails.zip')
    extracted_dir = os.path.join(data_dir, 'extracted_emails')
    csv_path = os.path.join(extracted_dir, 'Phishing_Email.csv') 

    # Unzip the dataset if it hasn't been unzipped
    if not os.path.exists(extracted_dir):
        print(f"Unzipping {zip_path} to {extracted_dir}...")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extracted_dir)
        print("Unzipping complete.")
    else:
        print(f"Dataset already unzipped in {extracted_dir}.")

    # Load the dataset
    if os.path.exists(csv_path):
        print(f"Loading data from {csv_path}...")
        df = pd.read_csv(csv_path)
        print("Data loaded successfully.")
    else:
        print(f"Error: CSV file not found at {csv_path}. Please check the file name inside the zip.")
        return None

    # Initial cleaning
    print("Performing initial data cleaning...")
    df.dropna(inplace=True)
    df.drop_duplicates(inplace=True)
    print(f"Shape after cleaning: {df.shape}")

    # Feature Engineering
    print("Extracting features...")
    df = extract_features(df)
   
    return df

if __name__ == "__main__":
    processed_df = load_and_preprocess_data()
    if processed_df is not None:
        # Define the output path
        output_dir = 'data'
        output_filename = 'preprocessed_phishing_emails.csv'
        output_path = os.path.join(output_dir, output_filename)

        # Save the processed dataframe
        print(f"Saving preprocessed data to {output_path}...")
        processed_df.to_csv(output_path, index=False)
        print("Preprocessed data saved successfully.")

        print("\nPreprocessed DataFrame head:")
        print(processed_df.head())
