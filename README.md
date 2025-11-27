# Customer Churn Analysis

## Overview

This project explores **customer churn patterns** in a telecom company using Python.  
We analyze various factors like tenure, contract type, senior citizen status, and payment method to uncover what drives customer retention or churn.

---

## Tools & Libraries

- **pandas** – Data cleaning and manipulation  
- **matplotlib** & **seaborn** – Data visualization  
- **numpy** – Numerical computations  
- **VS Code** – Development environment  

---

## Dataset Information

The dataset used is `Customer Churn.csv`, containing information on:
- Customer demographics  
- Subscription details  
- Payment methods  
- Churn status (Yes/No)

---

## Data Cleaning Steps

- Replaced blank values in `TotalCharges` with `0` and converted to float.
- Converted `SeniorCitizen` column from `0/1` to `Yes/No`.  
- Checked for duplicates and null values  
- Verified data types for analysis readiness  

---

## Exploratory Data Analysis (EDA)

The following visualizations were generated:

### 1️. Count of Customers by Churn
Shows the number of customers who stayed vs. churned.

### 2️. Churn Percentage
Pie chart visualizing churn vs. non-churn ratio.

### 3️. Churn by Senior Citizen
Stacked bar chart comparing churn among senior and non-senior citizens.

### 4️. Tenure Distribution
Histogram showing churn trend over customer tenure.

### 5️. Churn by Contract Type
Bar plot showing contract types with highest churn rate.

### 6️. Service-Based Churn Comparison
Multiple subplots analyzing features like InternetService, TechSupport, StreamingTV, etc.

### 7️. Churn by Payment Method
Comparison of churn rate across different payment options.

---

## Visualizations Preview

| Visualization | Description |
|----------------|--------------|
| ![Churn Count](plots/churn_count.png) | Count of churned vs. retained customers |
| ![Churn Percentage](plots/pie_churned.png) | Churn percentage |
| ![Churn SeniorCitizen](plots/churn_sr_cz.png) | Churn by senior citizen |
| ![Tenure Histogram](plots/tenure_hist.png) | Tenure distribution by churn |
| ![Contract Churn](plots/contract_churn.png) | Churn across contract types |
| ![Churn Distribution](plots/churn_distribution.png) | Service-Based churn comparison |
| ![Churn Payment](plots/payment_churn.png) | Churn by payment method |


---

## Key Results & Insights

- **Senior citizens** show higher churn tendency  
- **Short-tenure customers** are more likely to churn  
- **Month-to-month contracts** have the highest churn rate  
- **Electronic check payments** correlate with more churn  
- **Customers with online security and tech support** are less likely to churn  

---

## Conclusion

Proactive retention strategies like offering long-term contracts and enhanced support services can significantly reduce churn.
