import requests
import streamlit as st
import pandas as pd

import plotly.express as px
import plotly.graph_objs as go

# The url where I get data from
# MUST match the url offered by the router
#update this to make sense
API_URL = "http://127.0.0.1:8000/nordlight"


# Setting up what streamlit looks like
# Page config
st.set_page_config(
    page_title="NordLight Visualizations",
    layout="wide"
)

st.title("NordLight Visualizations")

# function for reading data
def get_data():
    response = requests.get(API_URL+"/quarter")
    response.raise_for_status()
    return response.json()

# call this get_data function -
def get_quarter_data() -> pd.DataFrame:
    # function gets called
    try:
        data = get_data()
    except requests.exceptions.RequestException as error:
        st.error(f"So I ran into an error: {error}")
        st.stop()

    # Streamlit uses
    # Set the data up as data frames
    df = pd.DataFrame(data)
    return df

measurements = {
        "oee_pct": "Overall Equipment Effectiveness",
        "scrap_rate_pct": "Scrap Rate %",
        "absenteeism_rate_pct": "Absenteeism Rate %",
        "employee_turnover_ann_pct": "Employee Turnover Annual %",
    }

def all_in_one_graph():
    # visualization stuff for clarity
    df = get_quarter_data()
    st.subheader("Visualization 1")
    st.dataframe(df)

# the actual graph
    chart_data=df.set_index("quarter")
    st.line_chart(chart_data["absenteeism_rate_pct"])

def separate_graphs():
    df = get_quarter_data()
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
    df = get_quarter_data()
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


def get_participant_data(url: str):
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def boxplot_test():
    st.subheader("Boxplots")

    #this should not be reading data
    # "/compareParticipants"


    survey_data = pd.read_csv("data/smelter_sparks_participants.csv")

    # prepare question groups:
    a_columns = [col for col in survey_data.columns if col.startswith("A")]
    b_columns = [col for col in survey_data.columns if col.startswith("B")]
    c_columns = [col for col in survey_data.columns if col.startswith("C")]

    rev_columns = [col for col in survey_data.columns if col.endswith("_rev")]

    boxplot_by_bucket(survey_data, a_columns)

    print("omg, I got here!")
    boxplot_by_bucket(survey_data, b_columns)
    boxplot_by_bucket(survey_data, c_columns)


def boxplot_by_bucket(input_data: pd.DataFrame, bucket: list):
    st.subheader(f"Bucket {bucket[0][0]}")
    cols = st.columns(len(bucket))
    for i, ac in enumerate(bucket):
        with cols[i]:
            fig = px.box(
                input_data,
                x="division",
                y=ac,
                points="outliers",
                title=f"{ac}",
                color="division",
            )
            fig.update_layout(
                showlegend=False,
                margin=dict(l=10, r=10, b=40, t=10),
            )
            st.plotly_chart(fig, use_container_width=True)


# separate_graphs()
# one_graph_per_div()

def participant_test():
    data = get_participant_data(API_URL + "/compareParticipants")
    st.subheader("Participant Comparison")
    st.dataframe(data)

    #From here it's a display issue.
    print("I think i got data")
    st.dataframe(
        data,
        use_container_width=True
    )
    fig = px.bar(
        data,
        x="measurement",
        y=["mean_d1", "mean_d2"],
        barmode="group",
        title="Mean score comparison",
        labels={
            "value": "Mean score",
            "measurement": "Survey question",
            "variable": "Survey period"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

boxplot_test()
participant_test()