# Text for "Project description & checklist"

**AI-Powered SMS Spam Detector**

Problem: Spam and scam text messages waste time and can trick people. We classify a message as spam or legitimate.

Data: UCI SMS Spam Collection, 5,574 labeled English messages (5,171 after removing duplicates).

What we build: An end-to-end scikit-learn Pipeline (TF-IDF Vectorizer + Logistic Regression), tuned with GridSearchCV and 5-fold cross-validation, evaluated with precision, recall and F1-score on a held-out 20% test set, and shown in a Streamlit web app.

Checklist:
- [x] Load and clean the dataset
- [x] Stratified train/test split
- [x] Pipeline with preprocessing and model
- [x] Cross-validated hyperparameter search
- [x] Evaluation on the held-out test set
- [x] Streamlit web app
- [ ] GitHub repository
- [ ] Web app deployed
