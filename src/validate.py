from pathlib import Path
import pandas as pd
assert Path("outputs/cohort_customer_counts.csv").exists()
assert Path("outputs/cohort_retention_rates.csv").exists()
r=pd.read_csv("outputs/cohort_retention_rates.csv")
numeric=[c for c in r.columns if str(c).isdigit()]
assert numeric
assert (r[numeric[0]].dropna().between(99.999,100.001)).all()
print("Validation passed.")
