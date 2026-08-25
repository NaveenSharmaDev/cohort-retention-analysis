SELECT Cohort_Month,Cohort_Index,Retention_Pct
FROM cohort_retention
WHERE Cohort_Month IN ('2010-12','2011-01')
ORDER BY Cohort_Month,Cohort_Index;
