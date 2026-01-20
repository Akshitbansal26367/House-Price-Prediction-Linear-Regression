import streamlit as st
import pickle
import numpy as np

with open('model.pkl', 'rb') as file:
    model = pickle.load(file)

st.title("🏡 Mumbai House Price Predictor")

st.write("Enter the details below to predict the price of the house:")

bhk = st.selectbox("Number of BHK", options=[1, 2, 3, 4])
area = st.number_input("Area (in sqft)", min_value=250, max_value=10000, step=10)
status_encoded = st.selectbox("Status", ['Ready to move', 'Under Construction'])
status_encoded = 0 if status_encoded == "Ready to move" else 1
age_encoded = st.selectbox("New or Old House", options=["New", "Resale"])
age_encoded = 0 if age_encoded == "New" else 1

type_options = ['Studio Apartment', 'Villa', 'Independent House', 'Apartment']
type_selected = st.selectbox("Type of House", type_options)

type_studioapartment = 0
type_villa = 0
type_independent_house = 0
type_apartment = 0

if type_selected == 'Studio Apartment':
    type_studioapartment = 1
elif type_selected == 'Villa':
    type_villa = 1
elif type_selected == 'Independent House':
    type_independent_house = 1
elif type_selected == 'Apartment':
    type_apartment = 1

if st.button("Predict Price"):
    features = np.array([[bhk, area, status_encoded, age_encoded,
                          type_studioapartment, type_villa, type_independent_house, type_apartment]])
    prediction = model.predict(features)
    st.success(f"🏠 Estimated House Price: ₹ {round(prediction[0], 2)} Lakhs")
