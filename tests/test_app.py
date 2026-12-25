import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd
import pytest
from data_utils import find_column, parse_amount, prepare_transactions

def test_find_column_prefers_transaction_size_not_generic_area():
    cols=["Area", "Transaction Size (sq.m)", "Property Size (sq.m)"]
    assert find_column(cols, ["transaction size (sq.m)", "transaction size", "property size (sq.m)", "area"]) == "Transaction Size (sq.m)"

def test_parse_amount_handles_commas_and_aed_prefix():
    parsed=parse_amount(pd.Series(["1,250,000", "AED 500,000", "not known"]))
    assert parsed.iloc[0] == 1250000
    assert parsed.iloc[1] == 500000
    assert pd.isna(parsed.iloc[2])

def test_prepare_transactions_drops_invalid_rows_and_keeps_source_fields():
    raw=pd.DataFrame({"Transaction Date":["01-02-2025","bad"],"Amount":["1,000","x"],"Area":["Downtown","Marina"]})
    out=prepare_transactions(raw,"Transaction Date","Amount")
    assert len(out)==1
    assert out.iloc[0]["amount_aed"]==1000
    assert out.iloc[0]["transaction_date"].month==2

def test_prepare_transactions_rejects_unusable_mapping():
    raw=pd.DataFrame({"Date":["bad"],"Amount":["x"]})
    with pytest.raises(ValueError, match="No rows"):
        prepare_transactions(raw,"Date","Amount")
