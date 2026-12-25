import pandas as pd

def test_transaction_amount_parsing():
    s=pd.Series(["1,250,000","500000"])
    parsed=pd.to_numeric(s.str.replace(",",""),errors="coerce")
    assert parsed.sum()==1750000

def test_invalid_dates_are_detectable():
    d=pd.to_datetime(pd.Series(["2024-01-01","not-a-date"]),errors="coerce")
    assert d.notna().sum()==1
