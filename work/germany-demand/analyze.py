"""Rebuild annual KPIs with independent SQL and pandas checks."""
from pathlib import Path
import sqlite3
import pandas as pd
from pandas.testing import assert_frame_equal

ROOT = Path(__file__).resolve().parent
def analyze():
    data = pd.read_csv(ROOT / "tourism.csv").sort_values("year").reset_index(drop=True)
    assert data.year.tolist() == list(range(2016, 2026)), "Check year coverage and uniqueness"
    assert data.notna().all().all() and (data.nights_m >= data.arrivals_m).all()
    assert (data.arrivals_m > 0).all()
    with sqlite3.connect(":memory:") as db:
        data.to_sql("tourism", db, index=False)
        result = pd.read_sql_query((ROOT / "metrics.sql").read_text(), db)
    expected = data.assign(stay_days=data.nights_m/data.arrivals_m,
        growth_pct=100*data.nights_m.pct_change(),
        index_2019=100*data.nights_m/data.loc[data.year.eq(2019),"nights_m"].item())
    assert_frame_equal(result, expected, rtol=1e-12, atol=1e-12)
    return result

if __name__ == "__main__":
    result = analyze()
    result.to_csv(ROOT / "metrics.csv", index=False, float_format="%.6f")
    print(result.round(3).to_string(index=False))
