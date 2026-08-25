WITH customer_cohort AS (
 SELECT CustomerID, MIN(substr(InvoiceDate,1,7)) Cohort_Month
 FROM retail_clean GROUP BY CustomerID
), activity AS (
 SELECT DISTINCT r.CustomerID,c.Cohort_Month,substr(r.InvoiceDate,1,7) Invoice_Month
 FROM retail_clean r JOIN customer_cohort c USING(CustomerID)
), indexed AS (
 SELECT CustomerID,Cohort_Month,Invoice_Month,
 ((CAST(substr(Invoice_Month,1,4) AS INTEGER)-CAST(substr(Cohort_Month,1,4) AS INTEGER))*12+
  (CAST(substr(Invoice_Month,6,2) AS INTEGER)-CAST(substr(Cohort_Month,6,2) AS INTEGER))) Cohort_Index
 FROM activity
), counts AS (
 SELECT Cohort_Month,Cohort_Index,COUNT(DISTINCT CustomerID) Active_Customers
 FROM indexed GROUP BY Cohort_Month,Cohort_Index
)
SELECT Cohort_Month,Cohort_Index,Active_Customers,
ROUND(100.0*Active_Customers/MAX(CASE WHEN Cohort_Index=0 THEN Active_Customers END)
OVER(PARTITION BY Cohort_Month),2) Retention_Pct
FROM counts ORDER BY Cohort_Month,Cohort_Index;
