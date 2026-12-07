import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("2027-Q2/data/q2_2027_nigeria_scans.csv")
df.columns = df.columns.str.strip()
df["outcome"] = df["outcome"].astype(str).str.strip()
df["zone"] = df["zone"].astype(str).str.strip()

print("Total Scans:", len(df))
print("\n--- Outcomes (%) ---")
print(df["outcome"].value_counts(normalize=True).mul(100).round(1))
print("\n--- By Geopolitical Zone ---")
print(pd.crosstab(df["zone"], df["outcome"]))
print("\n--- By Drug Class ---")
print(pd.crosstab(df["drug_class"], df["outcome"]))

pd.crosstab(df["drug_class"], df["outcome"]).plot(
    kind="bar",
    stacked=True,
    figsize=(8, 5),
    title="Q2 2027 Drug Authentication Outcomes by Class (Nigeria)",
)
plt.ylabel("Number of Scans")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig("2027-Q2/charts/fig1_outcome_by_drug_class.png", dpi=300)
plt.close()

df["zone"].value_counts().sort_index().plot(
    kind="bar",
    color="#1f77b4",
    figsize=(8, 4.5),
    title="Q2 2027 Scan Volume by Geopolitical Zone (Nigeria)",
)
plt.ylabel("Scans")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig("2027-Q2/charts/fig2_monthly_scan_volume.png", dpi=300)
plt.close()

print("\nCharts saved successfully!")
