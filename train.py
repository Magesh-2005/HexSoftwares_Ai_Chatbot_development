import json
import nltk
import pickle
import random
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import LabelEncoder

# Initialize Lemmatizer
lemmatizer = WordNetLemmatizer()

# Download necessary NLTK data
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('omw-1.4')

def load_data(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data

def preprocess_data(data):
    training_sentences = []
    training_labels = []
    labels = []
    
    for intent in data['intents']:
        for pattern in intent['patterns']:
            # Tokenize and simple preprocessing (could be expanded)
            # For TF-IDF we can pass the raw string if we want, but often some cleaning helps.
            # Here we will keep it simple and let TfidfVectorizer handle tokenization or do it explicitly.
            # We'll just pass the raw pattern string to the vectorizer, but maybe lowercased.
            training_sentences.append(pattern.lower())
            training_labels.append(intent['tag'])
        
        if intent['tag'] not in labels:
            labels.append(intent['tag'])
            
    return training_sentences, training_labels, labels

def train():
    data = load_data('intents.json')
    X, y, classes = preprocess_data(data)
    
    # Encode labels
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    
    # Create a pipeline with TF-IDF and Logistic Regression
    # We can use simple parameters for now
    model = make_pipeline(TfidfVectorizer(), LogisticRegression())
    
    print("Training model...")
    model.fit(X, y_encoded)
    print("Model trained.")
    
    # Save the model and label encoder
    with open('chat_model.pkl', 'wb') as f:
        pickle.dump(model, f)
        
    with open('label_encoder.pkl', 'wb') as f:
        pickle.dump(le, f)
        
    print("Model and Label Encoder saved.")

if __name__ == '__main__':
    train()
