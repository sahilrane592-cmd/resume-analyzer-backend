import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load dataset
data = pd.read_csv("dataset/job_roles.csv")

# Features and labels
X = data["Skills"]
y = data["Role"]

# Convert text into numerical vectors
vectorizer = TfidfVectorizer()
X_vector = vectorizer.fit_transform(X)

# Train the model
model = MultinomialNB()
model.fit(X_vector, y)


def predict_role(resume_text):

    resume_vector = vectorizer.transform([resume_text])

    prediction = model.predict(resume_vector)

    probabilities = model.predict_proba(resume_vector)

    confidence = max(probabilities[0]) * 100

    return prediction[0], round(confidence, 2)