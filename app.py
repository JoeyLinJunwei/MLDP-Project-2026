import joblib
import streamlit as st
import numpy as np
import pandas as pd

model = joblib.load('best_gb_model.pkl')
model_columns = joblib.load('model_columns.pkl')

st.image("Australia.jpg", caption="G'day mate!", use_container_width=True)

st.title("Australian Car Price Prediction")
st.caption("Welcome to the Australian Car Price Prediction App. Travelling to Australia? Wanna rent a car but not sure how much it costs? Fill in the details below to get an estimated price for your car!")

brand = st.selectbox("Brand", ['Abarth', 'Alfa', 'Aston', 'Audi', 'BMW', 'BYD', 'Bentley', 
                  'Chery', 'Chevrolet', 'Chrysler', 'Citroen', 'Cupra', 'Daewoo', 'Dodge', 
                  'FPV', 'Ferrari', 'Fiat', 'Ford', 'Foton', 'GWM', 'Genesis', 'Great', 
                  'HSV', 'Haval', 'Holden', 'Honda', 'Hyundai', 'Infiniti', 'Isuzu', 'Iveco', 
                  'Jaguar', 'Jeep', 'Kia', 'LDV', 'Lamborghini', 'Land', 'Lexus', 'MG', 
                  'Mahindra', 'Maserati', 'Mazda', 'McLaren', 'Mercedes-Benz', 'Mini', 
                  'Mitsubishi', 'Nissan', 'Opel', 'Peugeot', 'Porsche', 'Proton', 'Ram', 
                  'Renault', 'Rolls-Royce', 'Saab', 'Skoda', 'Smart', 'Ssangyong', 'Subaru', 
                  'Suzuki', 'Tata', 'Tesla', 'Toyota', 'Volkswagen', 'Volvo'])
used_or_new = st.selectbox("Condition", ['DEMO', 'NEW', 'USED'])  
drive_type = st.selectbox("Drive Type", ['4WD', 'AWD', 'Front', 'Other', 'Rear']) 
fuel_type = st.selectbox("Fuel Type", ['-', 'Diesel', 'Electric', 'Hybrid', 'LPG', 'Leaded', 'Premium', 'Unleaded'])  
body_type = st.selectbox("Body Type", ['Commercial', 'Convertible', 'Coupe', 'Hatchback', 'Other', 'People Mover', 'SUV', 'Sedan', 'Ute / Tray', 'Wagon']) 
year = st.slider("Year", min_value=1978, max_value=2023, value=2020)
engine = st.slider("Engine (liters)", min_value=0.0, max_value=7.3, value=2.0)  
fuel_consumption = st.slider("Fuel Consumption (L/100km)", min_value=1.7, max_value=27.0, value=7.0)
kilometres = st.number_input("Kilometres", min_value=1, max_value=526162, value=50000, step=1000)
cylinders_in_engine = st.slider("Cylinders in engine", min_value=2.0, max_value=12.0, value=4.0, step=1.0) 
doors = st.slider("Doors", min_value=2.0, max_value=5.0, value=4.0, step=1.0)
seats = st.slider("Seats", min_value=2.0, max_value=22.0, value=5.0, step=1.0)

if st.button("Predict Price"):
    # We are creating a dictionary to hold the input data
    input_data = {
        'Brand': brand,
        'Year': year,
        'UsedOrNew': used_or_new,
        'Engine': engine,
        'DriveType': drive_type,
        'FuelType': fuel_type,
        'FuelConsumption': fuel_consumption,
        'Kilometres': kilometres,
        'CylindersinEngine': cylinders_in_engine,
        'BodyType': body_type,
        'Doors': doors,
        'Seats': seats
    }

    # Converting the dictionary into a dataframe
    df_input = pd.DataFrame({
        'Brand': [brand],
        'Year': [year],
        'UsedOrNew': [used_or_new],
        'Engine': [engine],
        'DriveType': [drive_type],
        'FuelType': [fuel_type],
        'FuelConsumption': [fuel_consumption],
        'Kilometres': [kilometres],
        'CylindersinEngine': [cylinders_in_engine],
        'BodyType': [body_type],
        'Doors': [doors],
        'Seats': [seats]
    })

    # Here we need to define all the possible categorical values because below, during encoding, drop_first=True will drop the first category it sees (Abarth for Brand, DEMO for Condition, etc.)
    # And because of that, Brand, Condition etc. will be empty
    # Therefore, we define all the possible values and then convert the input data into categorical with those possible values
    # So that when we do OHE, even though the first category is dropped, the rest of the categories will still be there
    # So whatever the user selects, it will be selected as 1 and the rest will be 0. So if Abarth is selected, Abarth will be 1 and the rest of the brands will be 0. If BMW is selected, BMW will be 1 and the rest will be 0 etc...
    all_brands = ['Abarth', 'Alfa', 'Aston', 'Audi', 'BMW', 'BYD', 'Bentley', 
                  'Chery', 'Chevrolet', 'Chrysler', 'Citroen', 'Cupra', 'Daewoo', 'Dodge', 
                  'FPV', 'Ferrari', 'Fiat', 'Ford', 'Foton', 'GWM', 'Genesis', 'Great', 
                  'HSV', 'Haval', 'Holden', 'Honda', 'Hyundai', 'Infiniti', 'Isuzu', 'Iveco', 
                  'Jaguar', 'Jeep', 'Kia', 'LDV', 'Lamborghini', 'Land', 'Lexus', 'MG', 
                  'Mahindra', 'Maserati', 'Mazda', 'McLaren', 'Mercedes-Benz', 'Mini', 
                  'Mitsubishi', 'Nissan', 'Opel', 'Peugeot', 'Porsche', 'Proton', 'Ram', 
                  'Renault', 'Rolls-Royce', 'Saab', 'Skoda', 'Smart', 'Ssangyong', 'Subaru', 
                  'Suzuki', 'Tata', 'Tesla', 'Toyota', 'Volkswagen', 'Volvo']
    
    all_conditions = ['DEMO', 'NEW', 'USED']
    all_drive_types = ['4WD', 'AWD', 'Front', 'Other', 'Rear']
    all_fuel_types = ['-', 'Diesel', 'Electric', 'Hybrid', 'LPG', 'Leaded', 'Premium', 'Unleaded']
    all_body_types = ['Commercial', 'Convertible', 'Coupe', 'Hatchback', 'Other', 'People Mover', 'SUV', 'Sedan', 'Ute / Tray', 'Wagon']

    # Convert to categorical with ALL possible values
    df_input['Brand'] = pd.Categorical(df_input['Brand'], categories=all_brands)
    df_input['UsedOrNew'] = pd.Categorical(df_input['UsedOrNew'], categories=all_conditions)
    df_input['DriveType'] = pd.Categorical(df_input['DriveType'], categories=all_drive_types)
    df_input['FuelType'] = pd.Categorical(df_input['FuelType'], categories=all_fuel_types)
    df_input['BodyType'] = pd.Categorical(df_input['BodyType'], categories=all_body_types)

    # What we are doing here is to convert categorical variables into numbers via OHE
    data_encoded = pd.get_dummies(df_input, drop_first=True)

    # What we are doing here in simple words is to ensure that all the columns that were present during model training are also present in the new input data
    for col in model_columns:
        if col not in data_encoded.columns:
            data_encoded[col] = 0
    
    # What we are doing here in simple words is to ensure that the order of columns in the input data matches the order of columns that the model was trained on
    data_encoded = data_encoded[model_columns]

    # Now we will make a prediciton on the price of the vehicle
    y_unseen_pred = model.predict(data_encoded)[0]
    st.success(f"The predicted price of the car is: AUD {np.round(y_unseen_pred, 2)}")