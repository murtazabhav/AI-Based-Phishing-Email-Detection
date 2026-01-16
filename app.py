import pickle

# load saved model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

print("🔐 Phishing Detection System Ready")
print("Type email text below (type 'exit' to quit)")

while True:
    email = input("\n📧 Email: ")

    if email.lower() == "exit":
        break

    email_vec = vectorizer.transform([email])
    prediction = model.predict(email_vec)[0]

    if prediction == 1:
        print("🚨 PHISHING EMAIL DETECTED")
    else:
        print("✅ Legitimate Email")
