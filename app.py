import streamlit as st
import pandas as pd
from preprocessing import clean_text_series
import pickle

st.set_page_config(page_title="Fake News Detection App",layout="centered")
st.title("Fake News Detection App")
st.write("Enter a news to predict whether it is fake or not-->")

def load_model():
    return pickle.load(open("fake_news_detection_model.pkl","rb"))
model=load_model()

with st.form("News Input"):
    text=st.text_input("News")
    
    submit=st.form_submit_button("Predict")

if submit:
    input_df=pd.DataFrame([{"text":text}])
    
    prediction=model.predict(input_df['text'])[0]

    if prediction==1:
        st.error("Fake News")
    else:
        st.success("Real News")