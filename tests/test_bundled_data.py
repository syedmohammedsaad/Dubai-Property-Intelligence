from pathlib import Path
import pandas as pd

def test_bundled_dld_summaries_reconcile_to_source_coverage():
    root=Path(__file__).resolve().parents[1]/"data"
    monthly=pd.read_csv(root/"dld_monthly_2026.csv")
    areas=pd.read_csv(root/"dld_top_areas_2026.csv")
    types=pd.read_csv(root/"dld_property_types_2026.csv")
    assert len(monthly)==12
    assert monthly.source_records.sum()==213792
    assert monthly.distinct_reference_numbers.sum()==206633
    assert set(types.property_type)=={"Building","Land","Unit"}
    assert areas.source_records.sum()>0
    assert monthly.reported_value_sum_aed.gt(0).all()
