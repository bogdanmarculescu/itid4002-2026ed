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

def display_raw_data():
    st.subheader("Quarter Data")
    st.dataframe(df)

def display_line_chart():
    st.subheader("Quarter Data Visualization")
    chart_data = df.set_index("quarter")
    st.line_chart(chart_data["absenteeism_rate_pct"])

# Bar chart example
def display_bar_chart():
    st.subheader("Quarter Data Visualization - Bar Chart")
    chart_data = df.set_index("quarter")
    st.bar_chart(chart_data["absenteeism_rate_pct"])


# More structure
measurements = {
    "oee_pct": "Overall Equipment Effectiveness (%)",
    "scrap_rate_pct": "Scrap rate (%)",
    "absenteeism_rate_pct": "Absenteeism rate (%)",
    "employee_turnover_ann_pct": "Annual employee turnover (%)"
}

def one_graph_per_div():
    st.subheader("Quarter Data Visualization - one graph per div")
    divisions = sorted(df["division"].unique())
    for division in divisions:
        st.subheader(f"Quarter Data Visualization - {division}")
        div_data=df[df["division"] == division]
        div_data=div_data.sort_values("quarter")
        chart_data = div_data.set_index("quarter")[
            list(measurements.keys())
        ]

        st.line_chart(
            chart_data,
            height=500,
        )

        with st.expander("Underlying data"):
            st.dataframe(div_data)

def one_graph_per_measurement():
    st.subheader("Quarter Data Visualization - one graph per measurement")
    divisions = sorted(df["division"].unique())

    for column, label in measurements.items():
        st.subheader(f"Quarter Data Visualization - {label}")

        chart_data = df.pivot(
            index="quarter",
            columns="division",
            values=column
        )
        chart_data = chart_data.sort_index()

        st.line_chart(
            chart_data,
            height=500,
        )



display_raw_data()
display_line_chart()
display_bar_chart()
one_graph_per_div()
one_graph_per_measurement()