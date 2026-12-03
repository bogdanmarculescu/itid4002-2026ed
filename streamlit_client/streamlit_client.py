import requests
import streamlit as st
import pandas as pd


# The url where I get data from
# MUST match the url offered by the router
API_URL = "http://127.0.0.1:8000/nordlight/quarter"


# Setting up what streamlit looks like
# Page config
st.set_page_config(
    page_title="NordLight Visualizations",
    layout="wide"
)

st.title("NordLight Visualizations")

# function for reading data
def get_data():
    response = requests.get(API_URL)
    response.raise_for_status()
    return response.json()

# call this get_data function -

# function gets called
try:
    data = get_data()
except requests.exceptions.RequestException as error:
    st.error(f"So I ran into an error: {error}")
    st.stop()

# Streamlit uses
# Set the data up as data frames
df = pd.DataFrame(data)

measurements = {
        "oee_pct": "Overall Equipment Effectiveness",
        "scrap_rate": "Scrap Rate %",
        "absenteeism_rate_pct": "Absenteeism Rate %",
        "employee_turnover_ann_pct": "Employee Turnover Annual %",
    }

def all_in_one_graph():
    # visualization stuff for clarity
    st.subheader("Visualization 1")
    st.dataframe(df)

# the actual graph
    chart_data=df.set_index("quarter")
    st.line_chart(chart_data["absenteeism_rate_pct"])

def separate_graphs():
    st.subheader("Visualization 2")
    st.dataframe(df)

    for column, label in measurements.items():
        st.subheader(f"Vis for {label}")

        divisions = sorted(df["division"].unique())
        chart_data = df.pivot(
            index="quarter",
            columns="division",
            values=column
        )
        chart_data = chart_data.sort_index()
        st.line_chart(chart_data, height=400)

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


separate_graphs()
one_graph_per_div()