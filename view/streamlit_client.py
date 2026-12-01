import streamlit as st
import requests
import pandas as pd

API_URL="http://localhost:8000/nordlight/quarters"

#Setting up the page
st.set_page_config(
    page_title="Quarters",
    layout="wide",
)
st.title("Quarters Visualization")
st.write("Quarter data retrieved from (our) API")

#Reading data - similar to reading external data
def get_quarter_data():
    response = requests.get(API_URL)
    response.raise_for_status()
    return response.json()

try:
    quarter_data = get_quarter_data()

except requests.exceptions.RequestException as error:
    st.error(f"SO, ran into an error: {error}")
    st.stop()

# Streamlit uses Pandas DataFrames to prepare data for display
df = pd.DataFrame.from_dict(quarter_data)

st.subheader("Quarter Data")
st.dataframe(df)

st.subheader("Quarter Data Visualization")
chart_data = df.set_index("quarter")
st.line_chart(chart_data["absenteeism_rate_pct"])

# Bar chart example

st.subheader("Quarter Data Visualization - Bar Chart")
st.bar_chart(chart_data["absenteeism_rate_pct"])


