import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("iot_smart_home_data.csv")

# Define keywords for sensitive and consent-related columns
sensitive_keywords = [
    'location', 'camera', 'microphone', 'audio', 'video',
    'sleep', 'behavior', 'movement', 'identity', 'age',
    'gender', 'health', 'emotion', 'door', 'presence', 'activity'
]
consent_keywords = ['consent', 'permission', 'agreement', 'logged', 'opt_in']

# Detect columns matching keywords
def detect_columns(df, keywords):
    found = []
    for col in df.columns:
        for word in keywords:
            if word.lower() in col.lower():
                found.append(col)
                break
    return found

sensitive_cols = detect_columns(df, sensitive_keywords)
consent_cols = detect_columns(df, consent_keywords)

# Assign ethical concern scores
def ethical_score(col_name):
    name = col_name.lower()
    if any(kw in name for kw in ['camera', 'microphone', 'video']):
        return 3  # High risk
    elif any(kw in name for kw in ['location', 'movement', 'sleep', 'emotion']):
        return 2  # Medium risk
    elif any(kw in name for kw in ['age', 'gender', 'door']):
        return 1  # Low risk
    else:
        return 0  # No known concern

# Build ethical report
report = []
for col in sensitive_cols:
    score = ethical_score(col)
    report.append({
        'Column': col,
        'Ethical Concern Score (0–3)': score,
        'Concern Level': ['None', 'Low', 'Medium', 'High'][score]
    })

# Display report
ethics_df = pd.DataFrame(report)
if ethics_df.empty:
    print("✅ No ethically sensitive columns were detected.")
else:
    print("🔎 Ethical Risk Assessment Report:")
    print(ethics_df)

# Report consent status
if consent_cols:
    print("\n✅ Consent-related columns found:", consent_cols)
else:
    print("\n⚠️ No explicit consent-related columns found. Consider ethical implications of implicit data capture.")

# Visualize counts
labels = ['Sensitive Columns Detected', 'Consent Columns Detected']
values = [len(sensitive_cols), len(consent_cols)]

plt.bar(labels, values, color=['orange', 'blue'])
plt.title("Ethical Indicators Detected in IoT Dataset")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# Optional: Save report to file
ethics_df.to_csv("ethical_audit_report_iot.csv", index=False)
print("\n📁 Ethical audit report saved as: ethical_audit_report_iot.csv")
