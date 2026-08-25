# 📊 Cohort & Retention Analysis

## Veda Technology – Data Analytics Internship | Task 2

A complete customer **Cohort & Retention Analysis** project developed as part of the Veda Technology Data Analytics Internship. The project analyzes customer purchasing behavior over time, measures monthly retention across acquisition cohorts, and converts the results into actionable business insights.

---

## 📌 Project Overview

Cohort analysis is a powerful customer analytics technique used to understand how groups of customers behave over time.

In this project, customers are grouped into cohorts based on their **first valid purchase month**. Their subsequent purchasing activity is then tracked month-by-month to calculate retention rates.

The analysis helps answer key business questions such as:

- Which customer cohorts retain the most customers?
- How quickly do customers drop off after their first purchase?
- Are newer customer cohorts performing better than older cohorts?
- Which cohorts demonstrate stronger long-term engagement?
- What business actions could improve customer retention?

---

## 🎯 Project Objectives

The primary objectives of this project are to:

1. Clean and prepare transactional customer data.
2. Identify each customer's first valid purchase month.
3. Assign customers to monthly acquisition cohorts.
4. Calculate customer retention across subsequent months.
5. Build cohort customer-count and retention-rate tables.
6. Visualize retention using heatmaps and retention curves.
7. Compare the performance of different customer cohorts.
8. Generate actionable business insights and recommendations.
9. Implement the analysis using Python, Pandas, SQL, and Excel.
10. Provide a reproducible and validated analytics pipeline.

---

## 🗂️ Dataset

**Dataset:** UCI Online Retail Dataset  
**Dataset ID:** 352  
**Source:** UCI Machine Learning Repository  
**Original Transaction Period:** 01-Dec-2010 to 09-Dec-2011

The dataset contains transactional records from a UK-based online retail business.

### Key Fields

| Field | Description |
|---|---|
| InvoiceNo | Unique invoice/transaction identifier |
| StockCode | Product/item code |
| Description | Product description |
| Quantity | Number of items purchased |
| InvoiceDate | Date and time of transaction |
| UnitPrice | Price per item |
| CustomerID | Unique customer identifier |
| Country | Customer country |

---

## 🛠️ Technology Stack

### Programming & Analytics
- Python
- Pandas
- NumPy

### Data Visualization
- Matplotlib
- Cohort Retention Heatmap
- Retention Curves

### Database & Querying
- SQL

### Spreadsheet Analysis
- Microsoft Excel
- OpenPyXL

### Development Environment
- Jupyter Notebook
- Visual Studio Code

### Version Control & CI
- Git
- GitHub
- GitHub Actions

---

## 🔄 Project Workflow

```text
Raw Transaction Data
        ↓
Data Cleaning & Validation
        ↓
Customer Identification
        ↓
First Purchase Month
        ↓
Cohort Assignment
        ↓
Monthly Purchase Activity
        ↓
Months Since First Purchase
        ↓
Retention Calculation
        ↓
Cohort Retention Matrix
        ↓
Heatmap & Retention Curves
        ↓
Business Insights
