# Customer Churn Analysis with Styled Plots
# ==========================================

# Importing necessary libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set global Seaborn style and font
sns.set_theme(style="whitegrid", palette="pastel", font="DejaVu Sans", font_scale=1.1)
plt.rcParams['axes.titlesize'] = 13
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['xtick.labelsize'] = 10
plt.rcParams['ytick.labelsize'] = 10

# Load dataset
df = pd.read_csv('Customer Churn.csv')

# DATA CLEANING & PREPARATION
# ===========================

# Replace blank strings in 'TotalCharges' with 0 and convert the column to float
df["TotalCharges"] = df["TotalCharges"].replace(" ", "0")
df["TotalCharges"] = df["TotalCharges"].astype("float")

# Display dataset info to check data types and non-null counts
df.info()

# Check for missing values in each column
print(df.isnull().sum())

# Get summary statistics for numeric columns
print(df.describe())

# Check for duplicated rows in the dataset
print(df.duplicated())

# Check if there are any duplicate customer IDs
print(df["customerID"].duplicated().sum())

# Convert 'SeniorCitizen' column from 0/1 to 'Yes'/'No' for better readability
def conv(value):
    if value == 1:
        return "Yes"
    else:
        return "No"

df["SeniorCitizen"] = df["SeniorCitizen"].apply(conv)
print(df["SeniorCitizen"])

# EXPLORATORY DATA ANALYSIS (EDA)
# ===============================

# 1️. Count of Customers by Churn
plt.figure(figsize=(6, 4))
ax = sns.countplot(x="Churn", data=df, hue=None)
ax.bar_label(ax.containers[0], fontsize=10, color='black', weight='bold')
plt.title("Count of Customers by Churn", fontsize=13, fontweight='bold')
plt.xlabel("Churn Status")
plt.ylabel("Number of Customers")
plt.show()

# 2️. Percentage of Churned Customers
plt.figure(figsize=(4, 4))
gb = df.groupby("Churn").agg({'Churn': "count"})
plt.pie(
    gb['Churn'], 
    labels=gb.index, 
    autopct="%1.2f%%", 
    colors=sns.color_palette("pastel", 2),
    textprops={'fontsize': 10, 'fontweight': 'bold'}
)
plt.title("Percentage of Churned Customers", fontsize=13, fontweight='bold')
plt.show()

# 3️. Churn by Senior Citizen (Stacked Bar Chart)
total_counts = df.groupby('SeniorCitizen')['Churn'].value_counts(normalize=True).unstack() * 100

fig, ax = plt.subplots(figsize=(6, 5))
colors = sns.color_palette("pastel", 2)
total_counts.plot(kind='bar', stacked=True, ax=ax, color=colors)

for p in ax.patches:
    width, height = p.get_width(), p.get_height()
    x, y = p.get_xy()
    ax.text(x + width/2, y + height/2, f'{height:.1f}%', ha='center', va='center', fontsize=10, color='white', weight='bold')

plt.title('Churn by Senior Citizen (Stacked Bar Chart)', fontsize=13, fontweight='bold')
plt.xlabel('Senior Citizen')
plt.ylabel('Percentage (%)')
plt.xticks(rotation=0)
plt.legend(title='Churn', loc='upper right')
sns.despine()
plt.show()

# 4️. Tenure Distribution
plt.figure(figsize=(9, 4))
sns.histplot(
    x='tenure', 
    data=df, 
    bins=72, 
    hue='Churn', 
    palette="pastel", 
    element="step"
)
plt.title('Tenure Counts', fontsize=13, fontweight='bold')
plt.xlabel('Tenure (Months)')
plt.ylabel('Count')
plt.show()

# 5️. Churn by Contract Type
plt.figure(figsize=(7, 4))
ax = sns.countplot(x="Contract", data=df, hue='Churn', palette="pastel")
for container in ax.containers:
    ax.bar_label(container, fontsize=9, color='black', weight='bold')
plt.title("Count of Customers by Contract Type", fontsize=13, fontweight='bold')
plt.xlabel("Contract Type")
plt.ylabel("Customer Count")
plt.xticks(rotation=10)
plt.legend(title="Churn")
plt.show()

# 6️. Churn Distribution by Service Features
columns = [
    'PhoneService', 'MultipleLines', 'InternetService', 'OnlineSecurity',
    'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies'
]

# Define subplot grid dimensions
n_cols = 3
n_rows = (len(columns) + n_cols - 1) // n_cols
fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, n_rows * 3))
axes = axes.flatten()

# Create count plots for each service column
for i, col in enumerate(columns):
    sns.countplot(x=col, data=df, ax=axes[i], hue=df["Churn"], palette="pastel")
    axes[i].set_title(f'{col} vs Churn', fontsize=12, fontweight='bold')
    axes[i].set_xlabel(col)
    axes[i].set_ylabel('Count')
    axes[i].tick_params(axis='x', rotation=0)

# Remove unused subplots
for j in range(i + 1, len(axes)):
    fig.delaxes(axes[j])

plt.tight_layout()
plt.show()

# 7️. Churned Customers by Payment Method
plt.figure(figsize=(8, 5))
ax = sns.countplot(x="PaymentMethod", data=df, hue='Churn', palette="pastel")
for container in ax.containers:
    ax.bar_label(container, fontsize=9, color='black', weight='bold')
plt.title("Churned Customers by Payment Method", fontsize=13, fontweight='bold')
plt.xlabel("Payment Method")
plt.ylabel("Customer Count")
plt.xticks(rotation=0)
plt.legend(title="Churn")
sns.despine()
plt.show()
