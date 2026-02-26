import pandas as pd
import numpy as np

def generate_dataframe():
    data = {
        "name": ["Alice", "Bob", "Charlie"],
        "age": [25, 30, 35],
        "score": [88.5, 92.0, 79.5]
    }
    df = pd.DataFrame(data)
    df["age_plus_score"] = df["age"] + df["score"]
    return df

def compute_average_score(df):
    return np.mean(df["score"])
