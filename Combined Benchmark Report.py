import pandas as pd


data = [
    {
        'Dataset': 'Wearable Health Data',
        'Technique': 'Differential Privacy',
        'Privacy Level (ε)': 1.0,
        'Original Mean': 78.5,
        'DP Mean': 77.2,
        'MAE': round(abs(78.5 - 77.2), 2),
        'Sensitive Columns': 3,
        'Consent Columns': 0,
        'Ethical Risk Level': 'Medium'
    },
    {
        'Dataset': 'IoT Smart Home Data',
        'Technique': 'Differential Privacy',
        'Privacy Level (ε)': 1.0,
        'Original Mean': 65.3,
        'DP Mean': 64.1,
        'MAE': round(abs(65.3 - 64.1), 2),
        'Sensitive Columns': 0,
        'Consent Columns': 0,
        'Ethical Risk Level': 'Low (No Consent)'
    }
]

benchmark_df = pd.DataFrame(data)

print("\n📊 Combined Technical + Ethical Benchmark Report:\n")
print(benchmark_df)

benchmark_df.to_csv("ppt_benchmark_report.csv", index=False)
print("\n✅ Report saved as: ppt_benchmark_report.csv")
