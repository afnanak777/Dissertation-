import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the CSV files
health_df = pd.read_csv("wearable_health_data.csv")
iot_df = pd.read_csv("iot_smart_home_data.csv")

# Function for dataset overview
def explore_dataset(df, name):
    print(f"\n--- {name} ---")
    print("Shape:", df.shape)
    print("\nColumn Names:\n", df.columns.tolist())
    print("\nData Types:\n", df.dtypes)
    print("\nMissing Values:\n", df.isnull().sum())
    print("\nDescriptive Statistics:\n", df.describe(include='all'))

    # Correlation matrix for numeric data
    numeric_df = df.select_dtypes(include='number')
    if not numeric_df.empty:
        plt.figure(figsize=(10, 6))
        sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt=".2f")
        plt.title(f"Correlation Matrix: {name}")
        plt.show()

    # Distribution plots (up to 4 numeric columns)
    for col in numeric_df.columns[:4]:
        plt.figure(figsize=(6, 4))
        sns.histplot(df[col], kde=True, bins=30)
        plt.title(f"Distribution: {col} ({name})")
        plt.xlabel(col)
        plt.ylabel("Frequency")
        plt.show()

# Run exploration
explore_dataset(health_df, "Wearable Health Data")
explore_dataset(iot_df, "IoT Smart Home Data")
