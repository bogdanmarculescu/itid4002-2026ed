import pandas as pd

def read_survey_data(filename: str) -> pd.DataFrame:
    # read data
    df = pd.read_csv(filename)
    return df


def normalize_df(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()

    a_columns = [col for col in df.columns if col.startswith("A")]
    b_columns = [col for col in df.columns if col.startswith("B")]
    c_columns = [col for col in df.columns if col.startswith("C")]
    e_columns = [col for col in df.columns if col.startswith("E")]

    result[a_columns] = normalize_col(result, a_columns, 1.0, 5.0)
    result[b_columns] = normalize_col(result, b_columns, 1.0, 7.0)
    result[c_columns] = normalize_col(result, c_columns, 1.0, 5.0)
    result[e_columns] = normalize_col(result, e_columns, 1.0, 5.0)

    return result

def normalize_col(df: pd.DataFrame, columns, min_value: float, max_value: float) -> pd.DataFrame:
    result = df.copy()
    for column in columns:
        if max_value == min_value:
            result[column] = 0.0
        else:
            result[column] = (
                (result [column] - min_value) / (max_value - min_value)
            )
    return result





