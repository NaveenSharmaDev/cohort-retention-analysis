from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


INPUT = Path("outputs/cleaned_retail.csv")
OUT = Path("outputs")
FIG = Path("figures")


df = pd.read_csv(
    INPUT,
    parse_dates=["InvoiceDate"]
)

df["Invoice_Month"] = pd.to_datetime(
    df["Invoice_Month"]
).dt.to_period("M")

df["CustomerID"] = df["CustomerID"].astype(int)

df["Cohort_Month"] = df.groupby(
    "CustomerID"
)["Invoice_Month"].transform("min")

df["Cohort_Index"] = (
    (df.Invoice_Month.dt.year - df.Cohort_Month.dt.year) * 12
    + (df.Invoice_Month.dt.month - df.Cohort_Month.dt.month)
)


activity = df[
    ["CustomerID", "Cohort_Month", "Cohort_Index"]
].drop_duplicates()


counts = activity.pivot_table(
    index="Cohort_Month",
    columns="Cohort_Index",
    values="CustomerID",
    aggfunc="nunique"
)

retention = counts.div(
    counts[0],
    axis=0
) * 100


counts.reset_index().to_csv(
    OUT / "cohort_customer_counts.csv",
    index=False
)

retention.reset_index().to_csv(
    OUT / "cohort_retention_rates.csv",
    index=False
)


plt.figure(
    figsize=(12, 7)
)

im = plt.imshow(
    retention.values,
    aspect="auto",
    interpolation="nearest",
    vmin=0,
    vmax=100
)

plt.colorbar(
    im,
    label="Retention (%)"
)

plt.xticks(
    range(len(retention.columns)),
    [f"M+{int(x)}" for x in retention.columns]
)

plt.yticks(
    range(len(retention)),
    [str(x) for x in retention.index]
)

plt.xlabel("Months Since First Purchase")
plt.ylabel("Cohort Month")
plt.title("Customer Cohort Retention Heatmap")

plt.tight_layout()

plt.savefig(
    FIG / "cohort_retention_heatmap.png",
    dpi=180
)

plt.close()


for cohort in ["2010-12", "2011-01"]:

    p = pd.Period(
        cohort,
        freq="M"
    )

    if p in retention.index:

        plt.plot(
            retention.loc[p],
            marker="o",
            label=cohort
        )


plt.xlabel("Months Since First Purchase")
plt.ylabel("Retention (%)")
plt.title("Retention Curve Comparison")
plt.ylim(0, 105)
plt.grid(alpha=0.25)
plt.legend()

plt.tight_layout()

plt.savefig(
    FIG / "retention_curve_2_cohorts.png",
    dpi=180
)

plt.close()


print(
    retention.round(1)
)