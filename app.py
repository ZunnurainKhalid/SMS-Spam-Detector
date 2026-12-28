import streamlit as st
from joblib import load
from pathlib import Path

st.title('SMS Spam Detector')
st.write('Enter a message to check whether it is likely to be spam.')


@st.cache_resource
def load_model():
    return load(Path(__file__).with_name('model.joblib'))


model = load_model()
message = st.text_area('SMS message')

if st.button('Check message'):
    if not message.strip():
        st.warning('Please enter a message.')
    elif model.predict([message])[0] == 'spam':
        st.warning('Potential spam')
    else:
        st.success('Likely legitimate (ham)')

st.caption('Predictions may be incorrect. Avoid entering private information.')
