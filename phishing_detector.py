"""
Phishing Email Detection Model
A beginner-friendly machine learning model using Scikit-learn
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


# Step 1: Create a sample dataset
def create_sample_data():
    """Create sample phishing and legitimate emails"""
    
    # Phishing emails (suspicious content)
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
    
    # Legitimate emails (normal content)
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
    
    # Combine and label the data
    emails = phishing_emails + legitimate_emails
    labels = [1] * len(phishing_emails) + [0] * len(legitimate_emails)  # 1: Phishing, 0: Safe
    
    # Create DataFrame
    data = pd.DataFrame({
        'email': emails,
        'label': labels
    })
    
    return data


# Step 2: Extract features from emails
def extract_features(data):
    """Convert email text to numerical features using TF-IDF"""
    
    # Initialize TF-IDF vectorizer
    vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
    
    # Fit and transform emails
    X = vectorizer.fit_transform(data['email'])
    y = data['label']
    
    return X, y, vectorizer


# Step 3: Train the model
def train_model(X_train, y_train):
    """Train a Naive Bayes classifier"""
    
    model = MultinomialNB()
    model.fit(X_train, y_train)
    
    return model


# Step 4: Make predictions and evaluate
def evaluate_model(model, X_test, y_test):
    """Evaluate model performance"""
    
    # Make predictions
    y_pred = model.predict(X_test)
    
    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)
    
    # Get confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    
    # Get classification report
    report = classification_report(y_test, y_pred, target_names=['Safe', 'Phishing'])
    
    return y_pred, accuracy, cm, report


# Step 5: Visualize results (text-based)
def display_confusion_matrix(cm):
    """Display confusion matrix in text format"""
    
    print("\n    Confusion Matrix:")
    print("                 Predicted")
    print("                Safe | Phishing")
    print(f"    Actual Safe    {cm[0][0]:2d}  |   {cm[0][1]:2d}")
    print(f"    Actual Phishing {cm[1][0]:2d}  |   {cm[1][1]:2d}")
    print("\n    Legend: [True Negatives, False Positives]")
    print("            [False Negatives, True Positives]")


# Step 6: Test with new email
def test_new_email(model, vectorizer, email_text):
    """Test the model with a new email"""
    
    # Transform email to features
    email_features = vectorizer.transform([email_text])
    
    # Make prediction
    prediction = model.predict(email_features)[0]
    probability = model.predict_proba(email_features)[0]
    
    result = "Phishing" if prediction == 1 else "Safe"
    confidence = max(probability) * 100
    
    return result, confidence


# Main execution
def main():
    print("=" * 60)
    print("PHISHING EMAIL DETECTION MODEL")
    print("=" * 60)
    
    # Step 1: Create dataset
    print("\n[1] Creating sample dataset...")
    data = create_sample_data()
    print(f"    Total emails: {len(data)}")
    print(f"    Phishing emails: {sum(data['label'] == 1)}")
    print(f"    Safe emails: {sum(data['label'] == 0)}")
    
    # Step 2: Extract features
    print("\n[2] Extracting features...")
    X, y, vectorizer = extract_features(data)
    print(f"    Feature matrix shape: {X.shape}")
    
    # Step 3: Split data
    print("\n[3] Splitting data into train and test sets...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )
    print(f"    Training set: {X_train.shape[0]} emails")
    print(f"    Test set: {X_test.shape[0]} emails")
    
    # Step 4: Train model
    print("\n[4] Training Naive Bayes model...")
    model = train_model(X_train, y_train)
    print("    ✓ Model trained successfully")
    
    # Step 5: Evaluate model
    print("\n[5] Evaluating model performance...")
    y_pred, accuracy, cm, report = evaluate_model(model, X_test, y_test)
    
    print(f"\n    Accuracy: {accuracy * 100:.2f}%")
    
    # Step 6: Display confusion matrix
    print("\n[6] Confusion Matrix:")
    display_confusion_matrix(cm)
    
    print("\n    Classification Report:")
    print(report)
    
    # Step 7: Test with new emails
    print("\n[7] Testing with new emails:")
    print("    " + "-" * 56)
    
    test_emails = [
        "Verify your password immediately or account will be closed",
        "Your order has been processed and will arrive tomorrow",
        "Click here to update your billing information now"
    ]
    
    for email in test_emails:
        result, confidence = test_new_email(model, vectorizer, email)
        print(f"\n    Email: '{email}'")
        print(f"    Result: {result} (Confidence: {confidence:.2f}%)")
    
    print("\n" + "=" * 60)
    print("✓ Model evaluation complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
