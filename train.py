import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# load data
data = pd.read_csv("data/archive/emails.csv")

# 🔥 IMPORTANT: column names check
print(data.columns)

# assume columns are: 'text' and 'label'
data = data[['text', 'label']]

# 🔥 DROP NaN rows (THIS FIXES YOUR ERROR)
data = data.dropna()

# separate X and y
X = data['text']
y = data['label']

# vectorize text
vectorizer = TfidfVectorizer(stop_words='english')
X_vectorized = vectorizer.fit_transform(X)

# train model
model = LogisticRegression(max_iter=1000)
model.fit(X_vectorized, y)

print("✅ Model training successful")
import pickle

# save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

# save vectorizer
with open("vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("💾 Model & Vectorizer saved successfully")
