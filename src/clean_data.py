from pathlib import Path

import pandas as pd


# -------------------------------------------------------------------
# File Paths
# -------------------------------------------------------------------

DATA = Path("data/Online Retail.xlsx")
OUT = Path("outputs/cleaned_retail.csv")


# -------------------------------------------------------------------
# Load Dataset
# -------------------------------------------------------------------

df = pd.read_excel(DATA)


# -------------------------------------------------------------------
# Data Type Conversion
# -------------------------------------------------------------------

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

df["InvoiceNo"] = df["InvoiceNo"].astype(str)

df["CustomerID"] = pd.to_numeric(
    df["CustomerID"],
    errors="coerce"
)


# -------------------------------------------------------------------
# Data Cleaning
# -------------------------------------------------------------------

# Remove duplicate records
df = df.drop_duplicates()

# Keep records with a valid Customer ID
df = df[df["CustomerID"].notna()]

# Remove cancelled invoices
df = df[
    ~df["InvoiceNo"]
    .str.upper()
    .str.startswith("C")
]

# Keep only positive quantities and unit prices
df = df[
    (df["Quantity"] > 0)
    & (df["UnitPrice"] > 0)
]


# -------------------------------------------------------------------
# Feature Engineering
# -------------------------------------------------------------------

# Calculate revenue for each transaction
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Extract invoice month
df["Invoice_Month"] = (
    df["InvoiceDate"]
    .dt.to_period("M")
    .astype(str)
)


# -------------------------------------------------------------------
# Save Cleaned Dataset
# -------------------------------------------------------------------

OUT.parent.mkdir(exist_ok=True)

df.to_csv(
    OUT,
    index=False
)


# -------------------------------------------------------------------
# Summary
# -------------------------------------------------------------------

print(
    "Clean rows:",
    len(df),
    "Customers:",
    df.CustomerID.nunique(),
    "Orders:",
    df.InvoiceNo.nunique()
)