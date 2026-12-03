import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open('ford_model.pkl', 'rb'))
try:
    FEATURES = list(model.feature_names_in_)
except:
    FEATURES = pickle.load(open('columns.pkl', 'rb'))

st.title("🚗 FORD SHOWROOM")
st.write("Select Your Car 👇")

# WORKING IMAGE LINKS - anni load avthayi
cars = {
    "EcoSport": "https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?auto=format&fit=crop&w=400&q=80",
    "Mustang": "https://images.unsplash.com/photo-1584345604476-8ec5e12e42dd?auto=format&fit=crop&w=400&q=80",
    "Figo": "https://images.unsplash.com/photo-1542362567-b07e54358753?auto=format&fit=crop&w=400&q=80",
    "Endeavour": "https://images.unsplash.com/photo-1568605117036-5fe5e7bab0b7?auto=format&fit=crop&w=400&q=80",
    "Fiesta": "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?auto=format&fit=crop&w=400&q=80",
    "Aspire": "https://images.unsplash.com/photo-1555215695-3004980ad54e?auto=format&fit=crop&w=400&q=80",
}

# 6 cars ni 2 rows lo chupisthunnam
names = list(cars.keys())
for i in range(0, 6, 3):
    c1, c2, c3 = st.columns(3)
    for col, name in zip([c1, c2, c3], names[i:i+3]):
        with col:
            st.image(cars[name], caption=name, use_container_width=True)
            if st.button(name, key=f"btn_{name}", use_container_width=True):
                st.session_state.car = name

if "car" not in st.session_state:
    st.session_state.car = "EcoSport"

car = st.session_state.car
st.success(f"You Selected: {car}")

year = st.slider("Year", 2000, 2025, 2018)
km = st.number_input("KM Driven", 0, 300000, 50000)
mileage = st.number_input("Mileage", 0, 40, 18)
engine = st.number_input("Engine CC", 0, 5000, 1498)
power = st.number_input("Max Power", 0, 500, 100)
seats = st.number_input("Seats", 2, 8, 5)
owner = st.number_input("Owner", 1, 3, 1)

f1, f2, f3, f4 = st.columns(4)
with f1: p = st.button("⛽ Petrol", use_container_width=True)
with f2: d = st.button("🛢️ Diesel", use_container_width=True)
with f3: e = st.button("🔋 Electric", use_container_width=True)
with f4: h = st.button("Hybrid", use_container_width=True)
fuel = "Petrol" if p else "Diesel" if d else "Electric" if e else "Hybrid" if h else "Petrol"

t1, t2 = st.columns(2)
with t1: m = st.button("Manual", use_container_width=True)
with t2: a = st.button("Automatic", use_container_width=True)
trans = "Manual" if m else "Automatic" if a else "Manual"

if st.button("CHECK PRICE 💰", use_container_width=True):
    df = pd.DataFrame(0, index=[0], columns=FEATURES)
    vals = {'Year': year, 'year': year, 'KM_Driven': km, 'km_driven': km, 'Km_Driven': km,
            'Mileage': mileage, 'mileage': mileage, 'Engine': engine, 'engine': engine,
            'Max_Power': power, 'max_power': power, 'Seats': seats, 'seats': seats,
            'Owner': owner, 'owner': owner}
    for k, v in vals.items():
        if k in df.columns:
            df[k] = v
    for c in df.columns:
        cl = c.lower()
        if 'fuel' in cl:
            df[c] = 1 if cl.endswith(fuel.lower()) else 0
        if 'transmission' in cl:
            df[c] = 1 if cl.endswith(trans.lower()) else 0
        if ('model' in cl or 'name' in cl) and car.lower() in cl:
            df[c] = 1
    price = model.predict(df)[0]
    st.success(f"💰 {car} Price: ₹ {price:,.0f}")