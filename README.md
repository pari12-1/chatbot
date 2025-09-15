# 📘 NLP Chatbot with Flask
## 🔹 Project Summary

### This project is a Natural Language Processing (NLP) based chatbot built using Python, scikit-learn, and spaCy, wrapped in a Flask web app.

## The chatbot:

- Uses ML (TF-IDF + Logistic Regression) to classify user intents.
- Uses NLP (spaCy) for text preprocessing and Named Entity Recognition (NER).
- Loads intents and responses dynamically from a JSON dataset.
- Provides a simple web interface to chat with the bot in real time.
- It demonstrates how NLP + ML work together:
- NLP helps process language & extract entities.
- ML helps the chatbot learn and classify intents dynamically.

## 🔹 Features

- ✔ Intent classification with ML (Logistic Regression + TF-IDF)
- ✔ Named Entity Recognition with spaCy (optional)
- ✔ Flask web app interface
- ✔ JSON-based intent dataset (intents.json)
- ✔ Model persistence with joblib (no need to retrain every run)
- ✔ Easily extensible with new intents

## 🔹 Project Structure
``` 
NPL_CHATBOT/
│── intents.json         # Training patterns & responses
│── chatbot.py           # Core NLP + ML chatbot logic
│── app.py               # Flask web app
│── templates/
│    └── index.html      # Chat UI
│── static/              # (Optional: CSS/JS if extended)
│── requirements.txt     # Dependencies
│── README.md            # Documentation
```

## Install dependencies:
```
pip install -r requirements.txt
```
## Download spaCy model:
```
python -m spacy download en_core_web_sm
```
## 🔹 Running the Chatbot (Web Mode)
### Start the Flask app:
```
python app.py
```

Open in browser:
👉 http://127.0.0.1:5000/

## 🔹 Example Usage
```
User: hi
Bot: Hello! How can I help you?

User: what’s your name?
Bot: I’m PyBot, your AI assistant.

User: bye
Bot: Goodbye! Take care.
```
## 🔹 Requirements (requirements.txt)
```
Flask
nltk
spacy
scikit-learn
joblib
```
## ✨ Short Summary:
This project is a professional NLP chatbot built in Python. It combines ML (intent classification) and NLP (entity recognition), served via Flask with a simple web UI. You can extend it easily with new intents or even integrate APIs for real-world use.