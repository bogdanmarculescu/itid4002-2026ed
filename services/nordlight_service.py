from dataclasses import asdict
from typing import Dict

import pandas as pd
from pandas import DataFrame
from data import employee_data_reader
from data import read_survey_data
from model.employee import Employee
from model.quarter import Quarter

from sklearn.pipeline import Pipeline
from pipeline.survey_pipeline import SurveyPipeline
import re


class NordlightService:
    def __init__(self):
        self.employees = employee_data_reader.read_employee_data()
        self.quarters = employee_data_reader.read_quarter_data("division_performance.csv")

    def get_employees(self) -> list[Employee]:
        return self.employees

    def update_employees(self):
        self.employees = employee_data_reader.read_employee_data()

    def get_quarters(self) -> list[Quarter]:
        return self.quarters

    def update_quarters(self):
        self.quarters = employee_data_reader.read_quarter_data("division_performance.csv")


    def employee_comparison(self):
        # add stuff to data? like timing?
        d1 = pd.read_csv("data/org_health_survey.csv")
        d1["measured"] = 2024
        d2 = pd.read_csv("data/smelter_sparks_participants.csv")
        d2["measured"] = 2025

        d3 = pipeline

        survey_overview = pd.read_excel("data/survey_overview.xlsx")

        # Go through the entire dataset and normalize values
        # each entry, based on which scale it's in, assign a normalized value

        # Go through the entire dataset, and reverse those values that are _rev

        result = self.employee_changes(d1, d2, "A1_free_to_decide")
        return result

    def employee_changes(self, before: DataFrame, after: DataFrame, score_column):
        comparison = (before[["employee_id", score_column]]
                      .merge(
                after[["employee_id", score_column]],
                on="employee_id",
                suffixes=("_before", "_after")
        ).dropna())

        changes = (
                comparison[f"{score_column}_after"]
                - comparison[f"{score_column}_before"]
        )


        return {
            "boosted": int((changes > 0).sum()),
            "dragged": int((changes < 0).sum()),
            "unchanged": int((changes == 0).sum()),
            "average_change": float(changes.mean()),
        }

    def employee_change_magnitude(self, before: DataFrame, after: DataFrame, score_column):
        comparison = before[["employee_id", score_column]].merge(
            after[["employee_id", score_column]],
            on="employee_id",
            suffixes=("_before", "_after")
        ).dropna()

        changes = (
                comparison[f"{score_column}_after"]
                - comparison[f"{score_column}_before"]
        )
        improvements = changes[changes > 0]
        declines = changes[changes < 0]

        return {
            "average_improvement": (
                float(improvements.mean()) if len(improvements) else 0.0
            ),
            "average_decline": (
                float(declines.mean()) if len(declines) else 0.0
            ),
            "largest_improvement": (
                float(improvements.max()) if len(improvements) else 0.0
            ),
            "largest_decline": (
                float(declines.min()) if len(declines) else 0.0
            )
        }




    # Wider look at anaylsis - start
    def effect_comparison(self):
        # add stuff to data? like timing?
        #d1 = pd.read_csv("data/org_health_survey.csv")
        d1 = read_survey_data.read_survey_data("data/org_health_survey.csv")
        d1["measured"] = 2024

        #d2 = pd.read_csv("data/smelter_sparks_participants.csv")
        d2 = read_survey_data.read_survey_data("data/smelter_sparks_participants.csv")
        d2["measured"] = 2025

        #pipeline
        processing_pipeline = self.default_pipeline()

        processing_pipeline.fit(d1)

        d1 = processing_pipeline.transform(d1)
        d2 = processing_pipeline.transform(d2)

        result = self.comparing_quarters_with_pipelines(d1, d2)
        return result

    def default_pipeline(self) -> Pipeline:
        default_pipeline = SurveyPipeline()
        return default_pipeline

    def comparing_quarters(self, d1: DataFrame, d2: DataFrame):
        # can we merge them?
        df = pd.concat([d1, d2], ignore_index=True)

        #prepare question groups:
        a_columns = [col for col in df.columns if col.startswith("A")]
        b_columns = [col for col in df.columns if col.startswith("B")]
        c_columns = [col for col in df.columns if col.startswith("C")]

        groups = {
            "A": a_columns,
            "B": b_columns,
            "C": c_columns,
        }

        for group, columns in groups.items():
            print(group, len(columns), columns)

        question_columns = a_columns + b_columns + c_columns


        stats = df.groupby("measured")[question_columns].agg(
            ["mean", "std", "median", "min", "max"]
        )

        print(stats)
        return stats

    def comparing_quarters_with_pipelines(self, d1: DataFrame, d2: DataFrame):
        processing_pipeline = self.default_pipeline()

        d3 = pd.concat([d1, d2], ignore_index=True)
        processing_pipeline.fit(d3)

        d1 = processing_pipeline.transform(d1)
        d2 = processing_pipeline.transform(d2)

        #identify survey columns
        columns = [
            col for col in d1.columns
            if re.match(r"^[A-Z]\d+_", col) and col in d2.columns
        ]

        comparison = []

        for col in columns:
            mean1 = d1[col].mean()
            mean2 = d2[col].mean()

            sd1 = d1[col].std()
            sd2 = d2[col].std()

            comparison.append({
                "measurement": col,
                "mean_d1": round(float(mean1), 3),
                "mean_d2": round(float(mean2), 3),
                "sd_d1": round(float(sd1), 3),
                "sd_d2": round(float(sd2), 3),
                "mean_difference": round(float(mean2 - mean1), 3)
            })

        return comparison
