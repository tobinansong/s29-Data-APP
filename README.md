# Weather Forecast Dashboard

A Streamlit web application that displays weather forecasts for the next 7 days with interactive Plotly charts.

## Features

- Search weather forecasts by location
- Adjustable forecast range (1-7 days) via slider
- View different forecast types: Temperature, Precipitation, and Wind Speed
- Interactive line charts powered by Plotly

## Setup

1. Create a virtual environment:
   ```
   python -m venv venv
   ```

2. Activate the virtual environment:
   ```
   # Windows (Git Bash)
   source venv/Scripts/activate

   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   ```

3. Install dependencies:
   ```
   pip install streamlit plotly
   ```

4. Run the app:
   ```
   streamlit run main.py
   ```

The app will open in your browser at `http://localhost:8501`.

## Tech Stack

- **Python** - Backend language
- **Streamlit** - Web framework for data applications
- **Plotly** - Interactive charting library
