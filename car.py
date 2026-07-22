import streamlit as st
import pickle

# Loading the Model
model = pickle.load(open("Cardetails.pkl", "rb"))

# Title
st.title("🚗 Car Price Prediction ML Model")


# ------------------------
# INPUT FIELDS
# ------------------------

# Manufacturing Year
year = st.slider(
    "Car Manufactured Year",
    1994,
    2025,
    2018
)

# KM Driven
km = st.number_input(
    "No of KM Driven",
    min_value=0,
    value=50000
)

# Fuel Type
fuel = st.selectbox(
    "Fuel Type",
    ["CNG", "Diesel", "LPG", "Petrol"]
)

# Seller Type
seller = st.selectbox(
    "Seller Type",
    ["Dealer", "Individual", "Trustmark Dealer"]
)

# Transmission Type
transmission = st.selectbox(
    "Transmission Type",
    ["Automatic", "Manual"]
)

# Owner Type
owner = st.selectbox(
    "Owner Type",
    [
        "First Owner",
        "Fourth & Above Owner",
        "Second Owner",
        "Test Drive Car",
        "Third Owner"
    ]
)

# Engine CC
engine = st.slider(
    "Engine CC",
    500,
    5000,
    1200
)

# Max Power
power = st.slider(
    "Max Power",
    20,
    500,
    100
)

# Number of Seats
seats = st.slider(
    "No of Seats",
    2,
    10,
    5
)


# ------------------------
# ENCODING DICTIONARIES
# ------------------------

fuel_dict = {

    "CNG": 0,
    "Diesel": 1,
    "LPG": 2,
    "Petrol": 3

}


seller_dict = {

    "Dealer": 0,
    "Individual": 1,
    "Trustmark Dealer": 2

}


transmission_dict = {

    "Automatic": 0,
    "Manual": 1

}


owner_dict = {

    "First Owner": 0,
    "Fourth & Above Owner": 1,
    "Second Owner": 2,
    "Test Drive Car": 3,
    "Third Owner": 4

}


# Converting Text into Numbers

fuel = fuel_dict[fuel]

seller = seller_dict[seller]

transmission = transmission_dict[transmission]

owner = owner_dict[owner]


# ------------------------
# PREDICTION
# ------------------------

if st.button("Predict"):

    data = [[

        year,
        km,
        fuel,
        seller,
        transmission,
        owner,
        engine,
        power,
        seats

    ]]

    prediction = model.predict(data)

    price = int(prediction[0])

    st.success(
        f"Estimated Price = ₹ {price:,}"
    )

    
st.sidebar.title("About")

st.sidebar.write(
"""
Car Price Prediction ML Model

Made By:
Jishan
B.Tech CSE
"""
)