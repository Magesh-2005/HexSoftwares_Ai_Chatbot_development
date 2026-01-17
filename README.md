# AI Chatbot Development

A virtual agent application built with Python (Flask) and a Javascript frontend.
The chatbot uses TF-IDF and Logistic Regression to classify user intents and respond accordingly.

## Project Structure

- `app.py`: The Flask server and API.
- `train.py`: Script to train the NLP model.
- `intents.json`: Dataset of patterns and responses.
- `templates/index.html`: The Frontend interface.
- `static/`: CSS and JS files.

## Setup & Running

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Train the Model**:
   (Required on first run or after modifying `intents.json`)
   ```bash
   python train.py
   ```

3. **Run the Application**:
   ```bash
   python app.py
   ```

4. **Access**:
   Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Customization

- Edit `intents.json` to add more conversation topics.
- Run `python train.py` again to update the model.
