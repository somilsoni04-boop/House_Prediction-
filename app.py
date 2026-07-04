import streamlit as st
import pickle
import numpy as np

model=pickle.load(open('house_model.pkl',"rb"))
st.title('house price prediction')

size=st.number_input('enter house size(sq ft):',min_value=500,max_value=5000)
bedrooms=st.slider("number of bedrooms:",1,6)
if st.button('predict'):
    features=np.array([[size,bedrooms]])
    prediction=model.predict(features)[0]
    st.success(f"predicted price: ${prediction:,.2f}")
    