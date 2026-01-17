import json
import pickle
import random
from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

app = Flask(__name__)

# Load model and artifacts
try:
    with open('chat_model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('label_encoder.pkl', 'rb') as f:
        le = pickle.load(f)
    with open('intents.json', 'r') as f:
        intents = json.load(f)
except FileNotFoundError:
    print("Error: Model files not found. Please run train.py first.")
    exit(1)

def get_response(user_input):
    # Predict
    # The pipeline expects a list of strings
    prediction_idx = model.predict([user_input.lower()])[0]
    predicted_label = le.inverse_transform([prediction_idx])[0]
    
    # Get probability to threshold (optional, LogisticRegression supports predict_proba)
    probs = model.predict_proba([user_input.lower()])[0]
    confidence = max(probs)
    
    print(f"Debug: Input='{user_input}', Prediction='{predicted_label}', Confidence={confidence}")

    # If confidence is too low, we might return a fallback.
    # For now, let's just return the prediction.
    if confidence < 0.1:
         return "I'm sorry, I didn't quite understand that. Could you rephrase?"

    # Find response for the label
    for intent in intents['intents']:
        if intent['tag'] == predicted_label:
            return random.choice(intent['responses'])
            
    return "I'm not sure how to respond to that."

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message')
    if not user_message:
        return jsonify({'response': "Please say something."})
        
    bot_response = get_response(user_message)
    return jsonify({'response': bot_response})

if __name__ == '__main__':
    app.run(debug=True)
