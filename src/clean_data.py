from pathlib import Path
import pandas as pd
DATA=Path("data/Online Retail.xlsx"); OUT=Path("outputs/cleaned_retail.csv")
df=pd.read_excel(DATA)
df["InvoiceDate"]=pd.to_datetime(df["InvoiceDate"],errors="coerce")
df["InvoiceNo"]=df["InvoiceNo"].astype(str)
df["CustomerID"]=pd.to_numeric(df["CustomerID"],errors="coerce")
df=df.drop_duplicates()
df=df[df["CustomerID"].notna()]
df=df[~df["InvoiceNo"].str.upper().str.startswith("C")]
df=df[(df["Quantity"]>0)&(df["UnitPrice"]>0)]
df["Revenue"]=df["Quantity"]*df["UnitPrice"]
df["Invoice_Month"]=df["InvoiceDate"].dt.to_period("M").astype(str)
OUT.parent.mkdir(exist_ok=True); df.to_csv(OUT,index=False)
print("Clean rows:",len(df),"Customers:",df.CustomerID.nunique(),"Orders:",df.InvoiceNo.nunique())
