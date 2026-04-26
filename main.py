import streamlit as st
import plotly.express as px


st.title("Weather Forecast for the Next 7 Days")
place = st.text_input("Place:")
days = st.slider("Number of days to forecast:", min_value=1, max_value=7, help="Select the number of days for which you want to see the weather forecast.")

option = st.selectbox("Select the type of forecast:", ["Temperature", "Precipitation", "Wind Speed"])

st.subheader(f"{option} Forecast for {place} for the next {days} days")
# Here you would typically call a weather API to get the forecast data based on the user's input

def get_forecast_data(place, days, option):

  dates = ["2026-04-24", "2026-04-25", "2026-04-26", "2026-04-27", "2026-04-28", "2026-04-29", "2026-04-30"][:days]  # Example dates for the forecast

  temp_data = [20, 21, 19, 22, 23, 21, 20][:days]  # Example temperature data for the forecast
  temp_data = [days * 2 + i for i in range(days)]  # Replace with actual data retrieval logic based on the selected option

  percipitation_data = [0, 1, 0, 2, 0, 1, 0][:days]  # Example precipitation data for the forecast
  percipitation_data = [days * 0.5 + i for i in range(days)]  # Replace with actual data retrieval logic based on the selected option

  wind_speed_data = [5, 10, 7, 12, 8, 9, 6][:days]  # Example wind speed data for the forecast
  wind_speed_data = [days * 1.5 + i for i in range(days)]  # Replace with actual data retrieval logic based on the selected option
  
  return dates, temp_data, percipitation_data, wind_speed_data



dates, temp_data, percipitation_data, wind_speed_data = get_forecast_data(place, days, option)

data_map = {
    "Temperature": temp_data,
    "Precipitation": percipitation_data,
    "Wind Speed": wind_speed_data,
}

figure = px.line(x=dates, y=data_map[option], labels={"x": "Date", "y": option})
figure.update_xaxes(dtick="D1", tickformat="%Y-%m-%d")
st.plotly_chart(figure)