📊 Sales & Revenue Analysis Dashboard

Overview

The Sales & Revenue Analysis Dashboard is a Business Intelligence project developed using Python, SQL, and Power BI to analyze sales performance and generate actionable business insights.

The project focuses on transforming raw sales data into meaningful visualizations that help stakeholders monitor key performance indicators, identify trends, evaluate product performance, and make data-driven decisions.

---

Project Objectives

- Analyze overall sales performance.
- Track monthly sales trends.
- Identify top-performing products.
- Compare sales across different regions.
- Analyze category-wise sales distribution.
- Understand customer purchasing behavior.
- Build an interactive dashboard for business reporting.

---

Tools & Technologies

- Python
- Pandas
- Matplotlib
- SQL
- Power BI
- Microsoft Excel / CSV
- GitHub

---

Dataset Information

The dataset contains more than 9,800 sales records with the following information:

- Order ID
- Order Date
- Ship Date
- Customer ID
- Customer Name
- Segment
- Region
- State
- Category
- Sub-Category
- Product Name
- Sales

---

Data Cleaning & Preparation

The following preprocessing steps were performed:

- Removed missing values
- Removed duplicate records
- Converted date columns into datetime format
- Verified data consistency
- Prepared clean data for analysis and visualization

---

Key Performance Indicators (KPIs)

The dashboard provides the following KPIs:

- Total Sales
- Total Orders
- Total Customers
- Total Products
- Average Order Value

---

Dashboard Visualizations

Monthly Sales Trend

Analyzes sales performance over time and helps identify seasonal trends.

Sales by Region

Compares sales across different geographical regions.

Sales by Category

Shows the contribution of each product category to total sales.

Top Products Analysis

Identifies the highest revenue-generating products.

Customer Segment Analysis

Analyzes sales distribution among different customer segments.

Interactive Filters

Users can filter the dashboard by:

- Region
- Category
- Segment
- State
- Year

---

DAX Measures Used

Total Sales

Total Sales = SUM(Orders[Sales])

Total Orders

Total Orders = DISTINCTCOUNT(Orders[Order ID])

Total Customers

Total Customers = DISTINCTCOUNT(Orders[Customer ID])

Total Products

Total Products = DISTINCTCOUNT(Orders[Product ID])

Average Order Value

Avg Order Value =
DIVIDE(
    SUM(Orders[Sales]),
    DISTINCTCOUNT(Orders[Order ID])
)

---

Key Insights

- Identified top-performing products contributing significantly to revenue.
- Analyzed monthly sales trends and business growth patterns.
- Determined the highest-performing sales regions.
- Compared category-wise sales contributions.
- Evaluated customer segment performance.

---

Project Structure

Sales-Revenue-Analysis-Dashboard/
│
├── dataset/
├── python_analysis/
├── sql_queries/
├── dashboard/
│   └── Sales_Revenue_Dashboard.pbix
├── screenshots/
└── README.md

---

Future Enhancements

- Sales Forecasting
- Profit Analysis Dashboard
- Customer Segmentation using Machine Learning
- Automated Reporting
- Real-Time Dashboard Integration

---

Conclusion

This project demonstrates practical skills in data cleaning, data analysis, business intelligence, data visualization, and dashboard development. It showcases how raw sales data can be transformed into meaningful business insights that support strategic decision-making.

---

Author

Yaswanth Kumar Bandi

Aspiring Data Analyst | Python | SQL | Power BI | Data Visualization