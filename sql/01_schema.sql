DROP TABLE IF EXISTS retail_clean;
CREATE TABLE retail_clean (
 InvoiceNo TEXT, StockCode TEXT, Description TEXT, Quantity INTEGER, InvoiceDate TEXT,
 UnitPrice REAL, CustomerID INTEGER, Country TEXT, Revenue REAL, Invoice_Month TEXT
);
CREATE INDEX idx_retail_customer ON retail_clean(CustomerID);
CREATE INDEX idx_retail_invoice_month ON retail_clean(Invoice_Month);
