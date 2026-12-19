# Viva Preparation

## Explain the project in 30 seconds
"We classify SMS messages as spam or legitimate. TF-IDF turns each message into numbers, and Logistic Regression decides. Both are inside one scikit-learn Pipeline. GridSearchCV with 5-fold cross-validation picks the best settings, and we test once on 20% of the data that was kept aside."

## Questions and short answers

**What is a Pipeline?**
Steps joined into one object. Calling `fit` or `predict` runs all of them in order.

**Why use a Pipeline?**
To avoid data leakage. During cross-validation TF-IDF learns its words only from the training folds, not from the validation fold. It also lets the app pass raw text to the model.

**What is TF-IDF?**
A number for each word in a message. It is high when the word is frequent in this message but rare in other messages.

**What is Logistic Regression?**
A classifier that gives each word a weight, adds them up, and turns the total into a probability between 0 and 1. Above 0.5 means spam.

**What is 5-fold cross-validation?**
Training data is split into 5 parts. Train on 4, check on 1, repeat 5 times, and average the score.

**What does GridSearchCV do?**
Tries every combination in the grid with cross-validation. We have 2 × 2 × 2 × 4 × 2 = 64 combinations × 5 folds = 320 fits, then one final fit on all training data.

**What is `C`?**
It controls regularization. Small `C` means a simpler model; large `C` lets the model fit the training data more closely.

**Why `class_weight="balanced"`?**
Only about 13% of messages are spam. This gives mistakes on spam more weight.

**Why a held-out test set?**
It shows how the model works on new data. It was never used for training or tuning.

**Why stratify the split?**
So train and test have the same percentage of spam.

**Why not only accuracy?**
Saying "legitimate" every time would already be about 87% accurate but catch no spam.

**Precision, recall, F1?**
- Precision (93.8%): of messages we called spam, how many really were.
- Recall (91.6%): of all real spam, how many we caught.
- F1 (92.7%): one score balancing the two.

**Which metric matters most for a spam filter?**
Precision, because a real message wrongly marked as spam is worse than one spam left in the inbox. We tune with F1 so recall is not ignored either.

**Read the confusion matrix.**
896 legitimate correct, 8 legitimate wrongly flagged, 11 spam missed, 120 spam caught.

**Why did you remove duplicates?**
The same message in both train and test would make the score look better than it is.

**What are the limitations?**
Old English messages. For example, "Your bank account is locked. Verify your password at this link" gets only about 46% spam probability, so it is shown as legitimate.

**How would you improve it?**
Add newer labeled messages, include other languages, and compare other models such as Naive Bayes or SVM.

**What is `model.joblib`?**
The trained pipeline saved to a file, so the app does not train every time.

## Code tour

| Where | What to say |
|---|---|
| `train.py` → `load_data` | Reads and cleans the data |
| `train.py` → `build_search` | Pipeline, grid and cross-validation |
| `train.py` → `main` | Split, train, test, save |
| `app.py` | Loads the model and predicts what the user types |
