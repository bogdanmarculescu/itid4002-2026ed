import pandas as pd

def read_survey_data(filename: str) -> pd.DataFrame:
    # read data
    df = pd.read_csv(filename)
    return df

