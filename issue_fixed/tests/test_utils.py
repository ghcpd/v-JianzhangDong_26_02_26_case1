import pytest
from app.utils import generate_dataframe, compute_average_score

def test_generate_dataframe():
    df = generate_dataframe()
    assert df.shape[0] == 3
    assert "age_plus_score" in df.columns

def test_compute_average_score():
    df = generate_dataframe()
    avg = compute_average_score(df)
    assert avg > 0
