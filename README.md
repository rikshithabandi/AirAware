# 🌍 AirAware – Air Quality Analysis Dashboard

AirAware is an interactive dashboard built using Python, Pandas, and Streamlit to explore air pollution measurements across Indian cities.

## 🚀 Live Dashboard

[Open AirAware](https://airaware-lsgud5yo32db8gvo3xndhx.streamlit.app/)

## 📌 Features

- Explore air quality readings across Indian cities.
- Select a city and pollutant.
- View pollutant averages using charts.
- Explore city-level air quality records.
- Analyze pollutants such as PM2.5, PM10, NO2, CO, SO2, NH3, and OZONE.

## 🧠 Algorithms & Data Analysis Techniques

This project uses data-processing and statistical analysis techniques:

- **Missing Value Handling** – Removing records with missing pollutant averages.
- **Data Filtering** – Selecting records based on city and pollutant.
- **Grouping** – Organizing readings by city.
- **Aggregation (Mean)** – Calculating average pollutant levels.
- **Sorting** – Arranging pollutant readings for comparison.
- **Exploratory Data Analysis (EDA)** – Understanding patterns and distributions in the dataset.

## 🛠️ Technologies Used

- Python
- Pandas
- Streamlit
- Matplotlib

## 📂 Project Files

- `app.py` – Streamlit dashboard application.
- `air_quality.csv` – Air quality dataset.
- `requirements.txt` – Project dependencies.

## ▶️ Run Locally

1. Clone this repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:

   ```bash
   streamlit run app.py
   ```

## 📊 Dataset Note

This project analyzes an available snapshot of air quality measurements. It is an exploratory dashboard, not a pollution forecasting system or an official AQI calculator.

## 👩‍💻 Author

Created as a practical Python and data analysis project while learning AI Engineering.

