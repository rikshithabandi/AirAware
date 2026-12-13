import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AirAware",
    page_icon="🌍",
    layout="wide"
)

df = pd.read_csv("air_quality.csv")
df = df.dropna(subset=["pollutant_avg"])

st.title("🌍 AirAware")
st.subheader("Air Quality Analysis Dashboard")

st.write("Explore pollution measurements across Indian cities.")

cities = sorted(df["city"].unique())
selected_city = st.selectbox("Select a City", cities)

city_data = df[df["city"] == selected_city]

pollutants = sorted(city_data["pollutant_id"].unique())
selected_pollutant = st.selectbox("Select Pollutant", pollutants)

result = city_data[
    city_data["pollutant_id"] == selected_pollutant
]

average = result["pollutant_avg"].mean()

st.metric(
    f"Average {selected_pollutant} Reading",
    round(average, 2)
)

st.subheader("Pollution Measurements")

chart_data = city_data.groupby("pollutant_id")["pollutant_avg"].mean()
st.bar_chart(
    chart_data,
    horizontal=True
)

st.subheader("City Data")
st.dataframe(city_data)

st.caption("AirAware | Based on available air-quality data.")