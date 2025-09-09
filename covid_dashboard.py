# COVID-19 Data Dashboard
# Author: Bhumika Alhat 
# -----------------------------------

import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. Load Dataset
# -----------------------------
df = pd.read_csv("covid_data.csv")
print("First 5 rows of dataset:\n", df.head())

# -----------------------------
# 2. Data Cleaning
# -----------------------------
# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# Fill missing values if any
df = df.fillna(0)

# -----------------------------
# 3. Summary Statistics
# -----------------------------
print("\nSummary Statistics:")
print(df.groupby("country")[["confirmed", "deaths", "recovered"]].max())

# -----------------------------
# 4. Visualization
# -----------------------------
# Plot confirmed cases over time (per country)
plt.figure(figsize=(10,6))
for country in df["country"].unique():
    country_data = df[df["country"] == country]
    plt.plot(country_data["date"], country_data["confirmed"], label=country)

plt.title("COVID-19 Confirmed Cases Over Time")
plt.xlabel("Date")
plt.ylabel("Confirmed Cases")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -----------------------------
# 5. Example: Deaths vs Recovered (Bar Chart)
# -----------------------------
latest = df.groupby("country")[["deaths", "recovered"]].max()

latest.plot(kind="bar", figsize=(8,6))
plt.title("COVID-19 Deaths vs Recovered (Latest Available Data)")
plt.ylabel("Number of Cases")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
