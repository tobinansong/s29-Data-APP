import streamlit as st
import plotly.express as px


st.title("Weather Forecast for the Next 7 Days")
place = st.text_input("Place:")
days = st.slider("Number of days to forecast:", min_value=1, max_value=7, help="Select the number of days for which you want to see the weather forecast.")

option = st.selectbox("Select the type of forecast:", ["Temperature", "Precipitation", "Wind Speed"])

st.subheader(f"{option} Forecast for {place} for the next {days} days")
# Here you would typically call a weather API to get the forecast data based on the user's input

figure = px.line(x, y, labels)  # Replace with actual data and parameters to create the plot
st.plotly_chart(...)  # Replace with actual plotting code to visualize the forecast data