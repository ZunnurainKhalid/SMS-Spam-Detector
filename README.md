## Installation

pip install -r requirements.txt
## Train the model
python train.py
The trained pipeline is saved as model.joblib.
## Run the web app
python -m streamlit run app.py



The application loads the saved model using joblib.# SMS Spam Detector

A Programming for AI project that classifies SMS messages as spam or ham using a scikit-learn pipeline with TF-IDF and Logistic Regression. GridSearchCV selects the regularization parameter using five-fold cross-validation on the training set. A separate 20% test set is used for evaluation. The Streamlit application accepts a message and displays its predicted class.                                                     

Dataset: UCI SMS Spam Collection (Almeida and Hidalgo, 2011), https://archive.ics.uci.edu/dataset/228/sms+spam+collection.
