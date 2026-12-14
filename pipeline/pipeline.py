from sklearn.pipeline import Pipeline
from sklearn.base import BaseEstimator, TransformerMixin
import re
import pandas as pd

class ColumnNormalizer(BaseEstimator, TransformerMixin):

    def fit(self, X, y=None):
        # Identify survey columns (A1_, B1_, C1_, E1_, etc.)
        self.columns = [
            col for col in X.columns
            if re.match(r"^[A-Z]\d+_", col)
        ]

        # Calculate min/max independently for each column
        self.minimum = X[self.columns].min()
        self.maximum = X[self.columns].max()

        return self

    def transform(self, X):
        result = X.copy()

        for col in self.columns:
            min_value = self.minimum[col]
            max_value = self.maximum[col]

            if max_value == min_value:
                result[col] = 0.0
            else:
                result[col] = (
                    (result[col] - min_value)
                    / (max_value - min_value)
                )

        return result



class ReverseColumns(BaseEstimator, TransformerMixin):

    def __init__(self, suffix="_rev"):
        self.suffix = suffix

    def fit(self, X, y=None):
        self.columns_to_reverse = [
            col for col in X.columns
            if col.endswith(self.suffix)
        ]

        return self

    def transform(self, X):
        result = X.copy()

        for col in self.columns_to_reverse:
            result[col] = 1 - result[col]

        return result

processing_pipeline = Pipeline([
    ("normalize", ColumnNormalizer()),
    ("reverse", ReverseColumns())
])


class SurveyPipeline(Pipeline):
    def __init__(self):
        steps = [
            ("normalize", ColumnNormalizer()),
            ("reverse", ReverseColumns())
        ]
        Pipeline.__init__(self, steps=steps)

#survey_data = pd.read_csv("org_health_survey.csv")

#processed_data = processing_pipeline.fit_transform(
#    survey_data
#)

#print(processed_data)