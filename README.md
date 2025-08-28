# Phish Detector

## Overview

Phish Detector is a command-line application that uses a machine learning model to determine whether an email is a phishing attempt or legitimate. The application provides an interactive interface to guide the user through data preprocessing, model training, and email analysis, making it a complete tool for both using and developing the phishing detection model.

## Features

- **Interactive CLI**: A user-friendly command-line interface that guides the user through all steps.
- **Data Preprocessing**: Automatically processes raw email data into a clean, usable format for model training. Users can choose to re-process data or use an existing preprocessed file.
- **Model Training**: Trains a Logistic Regression model on the preprocessed data and saves the trained model for future use. Users can opt to train a new model or use a previously trained one.
- **Email Prediction**: Analyzes user-provided email text to predict whether it is phishing and provides a confidence score for the prediction.
- **Modular Structure**: The code is organized into logical modules for data processing, training, and prediction, making it easy to understand and extend.

## Project Structure

The project is organized into the following main directories and files:

```
phish-detector/
├── data/
│   ├── phishingemails.zip          # Raw email dataset (REQUIRED FOR TRAINING)
│   ├── preprocessed_phishing_emails.csv # Generated preprocessed data
│   └── extracted_emails/
├── models/
│   ├── phishing_model.joblib       # Generated trained model
│   └── tfidf_vectorizer.joblib     # Generated TF-IDF vectorizer
├── src/
│   ├── data_preprocessing.py       # Handles cleaning and feature extraction
│   ├── train_model.py              # Handles model training and saving
│   ├── predict.py                  # Handles the prediction logic
│   └── main.py                     # Main application entry point
└── requirements.txt                # Python dependencies
```

- **`data/`**: Contains the raw and processed datasets.
- **`models/`**: Stores the trained machine learning model and the TF-IDF vectorizer.
- **`src/`**: Contains all the source code.
  - **`data_preprocessing.py`**: A script to load the raw email data from the `.zip` file, clean the text (e.g., remove URLs, punctuation, stopwords), and extract features.
  - **`train_model.py`**: A script that takes the preprocessed data, trains a TF-IDF vectorizer and a Logistic Regression model, and saves them to the `models/` directory.
  - **`predict.py`**: A script that loads a trained model and vectorizer to predict the class of a new, unseen email.
  - **`main.py`**: The central script that provides the interactive command-line interface to orchestrate the preprocessing, training, and prediction processes.

## Installation

To set up and run this project locally, follow these steps:

1.  **Clone the repository** (or ensure you have the project files).

2.  **Create a virtual environment**. This is recommended to keep dependencies isolated.
    ```bash
    python -m venv .venv
    ```

3.  **Activate the virtual environment**.
    - On Windows:
      ```bash
      .venv\Scripts\activate
      ```
    - On macOS/Linux:
      ```bash
      source .venv/bin/activate
      ```

4.  **Install the required dependencies**.
    ```bash
    pip install -r requirements.txt
    ```

## How to Use

To run the application, execute the `main.py` script from the root directory of the project:

```bash
python src/main.py
```

The application will then guide you through the following steps:

1.  **Data Preprocessing**: It will first check for preprocessed data. If found, it will ask if you want to use it or re-process the raw data.
2.  **Model Training**: Next, it will check for a trained model. If one exists, it will ask if you want to use it or train a new one.
3.  **Model Selection**: If multiple models are available, you will be prompted to choose one.
4.  **Predict Email**: Finally, you will be prompted to paste the email text you want to analyze. The program will output a prediction (Phishing or Safe) along with a confidence score. You can analyze multiple emails or type `quit` to exit.

## Development Process

This application was developed by consolidating a set of standalone Python scripts into a single, cohesive command-line program.

1.  **Initial State**: The project started with three separate scripts: `data_preprocessing.py`, `train_model.py`, and `predict.py`. Each script had its own `if __name__ == "__main__":` block and was intended to be run independently.

2.  **Goal**: The objective was to create a user-friendly, interactive application that would allow a user to easily run the entire phishing detection pipeline without needing to execute each script manually.

3.  **Creating the Main Controller**: The `src/main.py` script was created to act as the central controller for the application. It was designed to:
    - Provide a clear, step-by-step interactive prompt for the user.
    - Import functions from the other scripts to perform the required actions.
    - Manage the flow of data, from raw emails to predictions.

4.  **Modularization and Refactoring**:
    - The core logic from the `if __name__ == "__main__":` blocks of the original scripts was encapsulated into functions.
    - The `predict.py` script was refactored to make the `predict_email` function more flexible. Instead of hardcoding the model file path, the function was modified to accept the model and vectorizer paths as arguments. This allowed the `main.py` script to dynamically select a model based on user input.

5.  **Final Application**: The result is a standalone program that guides the user through the entire process, from data preparation to prediction, making the tool much more accessible and usable.