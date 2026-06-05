# Phishing Email Detection Model

A simple machine learning project to classify emails as phishing or safe using Scikit-learn.

## 📋 Project Features

✓ **Sample Dataset**: 20 sample emails (10 phishing + 10 legitimate)  
✓ **Feature Extraction**: Uses TF-IDF to convert text to numerical features  
✓ **Machine Learning**: Trained with Naive Bayes classifier  
✓ **Evaluation**: Shows accuracy, confusion matrix, and classification report  
✓ **Testing**: Includes interactive script to test new emails  

## 🔍 How It Works

1. **Create Dataset**: Sample phishing and legitimate emails
2. **Extract Features**: Convert emails to numerical format using TF-IDF
3. **Split Data**: 70% training, 30% testing
4. **Train Model**: Naive Bayes classifier learns patterns
5. **Evaluate**: Check accuracy and performance metrics
6. **Test**: Predict on new emails

## 📦 Installation

```bash
pip install -r requirements.txt
```

## 🚀 Running the Project

### Option 1: View Full Model Training & Evaluation
```bash
python phishing_detector.py
```

This will:
- Train the model
- Display accuracy percentage
- Show confusion matrix
- Print classification report
- Test on sample emails

### Option 2: Interactively Test Your Own Emails
```bash
python test_email.py
```

This will:
- Load the trained model
- Let you type emails one by one
- Classify each as PHISHING or SAFE
- Show confidence percentage

## 📊 Understanding the Output

### Accuracy
- Percentage of correct predictions
- Higher is better (0-100%)

### Confusion Matrix
```
                 Predicted
                Safe | Phishing
Actual Safe     TN  |   FP
Actual Phishing FN  |   TP
```

- **TN**: True Negatives (correctly identified safe emails)
- **FP**: False Positives (safe emails marked as phishing)
- **FN**: False Negatives (phishing emails marked as safe)
- **TP**: True Positives (correctly identified phishing emails)

### Classification Report
- **Precision**: Of emails classified as phishing, how many really were?
- **Recall**: Of actual phishing emails, how many did we catch?
- **F1-Score**: Balance between precision and recall

## 🧠 Key Concepts

### TF-IDF (Term Frequency-Inverse Document Frequency)
- Converts text into numbers
- Measures how important each word is in an email
- High values = words that distinguish phishing from safe emails

### Naive Bayes Classifier
- Probabilistic algorithm
- Based on Bayes' theorem
- Good for text classification

### Training vs Testing
- **Training Set (70%)**: Model learns from these emails
- **Test Set (30%)**: Model is evaluated on unseen emails

## 💡 Beginner Tips

1. The accuracy might be low with sample data (this is normal!)
2. Real models use thousands of emails to train
3. Email features can include: URLs, sender info, headers, keywords
4. More data = Better predictions
5. Different algorithms can give different results

## 📝 Example Emails

### Phishing Examples
- "Click here to verify your account immediately"
- "Update your payment information now"
- "Your account will be closed unless you respond"

### Safe Examples
- "Your monthly statement is ready"
- "Thank you for your purchase"
- "Your package has been delivered"

## 🔧 Project Structure

```
├── phishing_detector.py    # Main training script
├── test_email.py           # Interactive testing script
├── requirements.txt        # Dependencies
└── README.md              # This file
```

## 📚 Further Learning

- Learn more about [TF-IDF](https://en.wikipedia.org/wiki/Tf%E2%80%93idf)
- Learn more about [Naive Bayes](https://en.wikipedia.org/wiki/Naive_Bayes_classifier)
- Explore [Scikit-learn documentation](https://scikit-learn.org/)
- Dataset: Try [UCI ML Repository](https://archive.ics.uci.edu/)

