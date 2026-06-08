import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
file_path = "Dataset for Data Analytics (1).xlsx"
df = pd.read_excel(file_path)

# Display first few rows
print("\nDataset Preview:")
print(df.head())

# Dataset Information
print("\nDataset Information:")
print(df.info())

print("\nDataset Shape:")
print(df.shape)

# -----------------------------
# BASIC STATISTICS
# -----------------------------
print("\n===== BASIC STATISTICS =====")

numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns

for col in numeric_cols:
    print(f"\nColumn: {col}")
    print("Count :", df[col].count())
    print("Mean  :", round(df[col].mean(), 2))
    print("Median:", df[col].median())

# -----------------------------
# MISSING VALUES
# -----------------------------
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# -----------------------------
# DESCRIPTIVE SUMMARY
# -----------------------------
print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe())

# -----------------------------
# OUTLIER DETECTION (IQR Method)
# -----------------------------
print("\n===== OUTLIER DETECTION =====")

for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]

    print(f"{col}: {len(outliers)} outliers found")

# -----------------------------
# TREND ANALYSIS
# -----------------------------
date_columns = [col for col in df.columns if 'date' in col.lower()]

if len(date_columns) > 0:

    date_col = date_columns[0]

    df[date_col] = pd.to_datetime(df[date_col])

    df['Month'] = df[date_col].dt.to_period('M')

    if len(numeric_cols) > 0:

        trend = df.groupby('Month')[numeric_cols[0]].mean()

        print("\n===== MONTHLY TREND =====")
        print(trend)

        plt.figure(figsize=(10, 5))
        trend.plot(marker='o')
        plt.title(f"Monthly Trend of {numeric_cols[0]}")
        plt.xlabel("Month")
        plt.ylabel(numeric_cols[0])
        plt.grid(True)
        plt.show()

# -----------------------------
# DISTRIBUTION PLOTS
# -----------------------------
for col in numeric_cols:

    plt.figure(figsize=(8, 4))
    plt.hist(df[col], bins=20)
    plt.title(f"Distribution of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.show()

# -----------------------------
# CORRELATION ANALYSIS
# -----------------------------
if len(numeric_cols) > 1:

    print("\n===== CORRELATION MATRIX =====")
    print(df[numeric_cols].corr())

# -----------------------------
# KEY OBSERVATIONS
# -----------------------------
print("\n===== KEY OBSERVATIONS =====")

print(f"Total Records: {len(df)}")
print(f"Total Columns: {len(df.columns)}")

for col in numeric_cols:
    print(
        f"{col} -> Mean: {round(df[col].mean(),2)}, "
        f"Median: {df[col].median()}, "
        f"Max: {df[col].max()}, "
        f"Min: {df[col].min()}"
    )

print("\nAnalysis Completed Successfully!")