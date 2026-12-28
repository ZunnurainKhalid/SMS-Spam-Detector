from joblib import dump
from pathlib import Path
from urllib.request import urlretrieve
from zipfile import ZipFile
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

DATA = Path(__file__).resolve().parent / 'data' / 'SMSSpamCollection'


def train():
    if not DATA.exists():
        DATA.parent.mkdir(exist_ok=True)
        archive = DATA.parent / 'sms.zip'
        urlretrieve('https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip', archive)
        with ZipFile(archive) as file:
            DATA.write_bytes(file.read('SMSSpamCollection'))
        archive.unlink()

    df = pd.read_csv(DATA, sep='\t', names=['label', 'message'], quoting=3)
    df = df.dropna().drop_duplicates(subset='message')
    X_train, X_test, y_train, y_test = train_test_split(
        df['message'], df['label'], test_size=0.2, random_state=42, stratify=df['label']
    )

    pipeline = Pipeline([
        ('tfidf', TfidfVectorizer()),
        ('model', LogisticRegression(max_iter=1000))
    ])
    params = {'model__C': [0.1, 1, 10]}
    search = GridSearchCV(pipeline, params, cv=5, scoring='f1_macro')
    search.fit(X_train, y_train)
    predictions = search.predict(X_test)

    print('Training samples:', len(X_train))
    print('Test samples:', len(X_test))
    print('Best parameters:', search.best_params_)
    print('Cross-validation F1:', search.best_score_)
    print('Test accuracy:', accuracy_score(y_test, predictions))
    print(classification_report(y_test, predictions, zero_division=0))
    print('Confusion matrix (ham, spam):')
    print(confusion_matrix(y_test, predictions, labels=['ham', 'spam']))

    dump(search.best_estimator_, 'model.joblib')
    return search.best_estimator_

if __name__ == '__main__':
    train()
