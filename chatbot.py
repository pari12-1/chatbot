import json
import random
import spacy
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

nlp = spacy.load("en_core_web_sm")

# Load intents
with open("intents.json", "r", encoding="utf-8") as file:
    intents = json.load(file)["intents"]

# Prepare training data
X_train, y_train = [], []
responses = {}

for intent in intents:
    tag = intent["tag"]
    responses[tag] = intent["responses"]
    for pattern in intent["patterns"]:
        X_train.append(pattern)
        y_train.append(tag)

# Load or train model
try:
    vectorizer = joblib.load("vectorizer.pkl")
    classifier = joblib.load("chatbot_model.pkl")
except:
    vectorizer = TfidfVectorizer()
    X_vectors = vectorizer.fit_transform(X_train)

    classifier = LogisticRegression()
    classifier.fit(X_vectors, y_train)

    joblib.dump(vectorizer, "vectorizer.pkl")
    joblib.dump(classifier, "chatbot_model.pkl")

def predict_intent(user_input):
    X_test = vectorizer.transform([user_input])
    return classifier.predict(X_test)[0]

def extract_entities(text):
    doc = nlp(text)
    return {ent.label_: ent.text for ent in doc.ents}

def chatbot_response(user_input):
    intent = predict_intent(user_input)
    if intent not in responses:
        intent = "fallback"

    response = random.choice(responses[intent])

    entities = extract_entities(user_input)
    if entities:
        response += f" (I noticed: {entities})"

    return response
