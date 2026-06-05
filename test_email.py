"""
Simple Interactive Email Classifier
Test new emails with the trained phishing detector
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB


def create_sample_data():
    """Create sample phishing and legitimate emails"""
    phishing_emails = [
        "Click here to verify your account immediately",
        "Urgent action required: confirm your password",
        "Update your payment information now",
        "Suspicious activity on your account - verify identity",
        "Reset your credentials by clicking this link",
        "You have won a prize! Click to claim",
        "Bank account compromised - act now",
        "Verify your identity to unlock account",
        "Special offer - confirm credit card details",
        "Your account will be closed unless you respond"
    ]
    
    legitimate_emails = [
        "Your monthly statement is ready",
        "Thank you for your purchase",
        "New features available in your dashboard",
        "Meeting reminder for tomorrow at 10 AM",
        "Your package has been delivered",
        "Welcome to our service",
        "Here is your receipt for the transaction",
        "Update on your account settings changes",
        "Newsletter: Latest news and updates",
        "Confirmation of your subscription renewal"
    ]
    
    emails = phishing_emails + legitimate_emails
    labels = [1] * len(phishing_emails) + [0] * len(legitimate_emails)
    
    return pd.DataFrame({'email': emails, 'label': labels})


def train_model():
    """Train and return the model"""
    data = create_sample_data()
    
    vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
    X = vectorizer.fit_transform(data['email'])
    y = data['label']
    
    model = MultinomialNB()
    model.fit(X, y)
    
    return model, vectorizer


def classify_email(model, vectorizer, email_text):
    """Classify an email as phishing or safe"""
    features = vectorizer.transform([email_text])
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0]
    
    result = "🚨 PHISHING" if prediction == 1 else "✓ SAFE"
    confidence = max(probability) * 100
    
    return result, confidence


def main():
    print("=" * 60)
    print("EMAIL CLASSIFIER - Test Your Emails")
    print("=" * 60)
    
    print("\n[Loading model...]")
    model, vectorizer = train_model()
    print("✓ Model ready!\n")
    
    print("Enter emails to classify (type 'exit' to quit):\n")
    
    while True:
        email = input("Email text: ").strip()
        
        if email.lower() == 'exit':
            print("\nGoodbye!")
            break
        
        if not email:
            print("Please enter an email.\n")
            continue
        
        result, confidence = classify_email(model, vectorizer, email)
        print(f"Result: {result}")
        print(f"Confidence: {confidence:.2f}%\n")


if __name__ == "__main__":
    main()
