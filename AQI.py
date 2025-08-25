# Air Quality Monitoring Analysis
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# =============================
# 1. Load and Merge Datasets
# =============================
files = {
    "Bengaluru": "C:/Users/deval/PycharmProjects/SkillDev/dataset/bengaluru_combined.csv",
    "Delhi": "C:/Users/deval/PycharmProjects/SkillDev/dataset/delhi_combined.csv",
    "Gwalior": "C:/Users/deval/PycharmProjects/SkillDev/dataset/gwalior_combined.csv",
    "Hyderabad": "C:/Users/deval/PycharmProjects/SkillDev/dataset/hyderabad_combined.csv",
    "Jaipur": "C:/Users/deval/PycharmProjects/SkillDev/dataset/jaipur_combined.csv",
    "Kolkata": "C:/Users/deval/PycharmProjects/SkillDev/dataset/kolkata_combined.csv",
    "Lucknow": "C:/Users/deval/PycharmProjects/SkillDev/dataset/lucknow_combined.csv",
    "Visakhapatnam": "C:/Users/deval/PycharmProjects/SkillDev/dataset/visakhapatnam_combined.csv",
}

dfs = []
for city, path in files.items():
    df = pd.read_csv(path)
    df["City"] = city
    dfs.append(df)

combined_df = pd.concat(dfs, ignore_index=True)

# =============================
# 2. Clean Data
# =============================
# Convert Timestamp to datetime
combined_df["Timestamp"] = pd.to_datetime(combined_df["Timestamp"], errors="coerce")

# Convert pollutant columns to numeric
pollutants = ["PM2.5", "PM10", "NO2", "NH3", "SO2", "CO", "O3"]
for col in pollutants:
    combined_df[col] = pd.to_numeric(combined_df[col], errors="coerce")

# Drop rows with no AQI data
combined_df = combined_df.dropna(subset=pollutants, how="all")

# Approximate AQI as mean of pollutants
combined_df["AQI"] = combined_df[pollutants].mean(axis=1)

# Extract Month and Year
combined_df["Year"] = combined_df["Timestamp"].dt.year
combined_df["Month"] = combined_df["Timestamp"].dt.month

# =============================
# 3. Create charts directory
# =============================
os.makedirs("charts", exist_ok=True)

# =============================
# 4. Bar Chart → Top Polluted Cities
# =============================
city_aqi = combined_df.groupby("City")["AQI"].mean().sort_values(ascending=False)

plt.figure(figsize=(10,6))
city_aqi.plot(kind="bar", color="crimson")
plt.title("Top Polluted Cities by Average AQI")
plt.ylabel("Average AQI")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/top_polluted_cities.png")
plt.show()

# =============================
# 5. Line Chart → AQI Trend Over Months
# =============================
monthly_aqi = combined_df.groupby(["Year","Month"])["AQI"].mean().reset_index()
monthly_aqi["Date"] = pd.to_datetime(monthly_aqi[["Year","Month"]].assign(DAY=1))

plt.figure(figsize=(12,6))
plt.plot(monthly_aqi["Date"], monthly_aqi["AQI"], marker="o", linestyle="-")
plt.title("AQI Trend Over Months")
plt.ylabel("Average AQI")
plt.xlabel("Time")
plt.grid(True)
plt.tight_layout()
plt.savefig("charts/aqi_trend.png")
plt.show()

# =============================
# 6. Pie Chart → Contribution of Pollutants
# =============================
pollutant_mean = combined_df[pollutants].mean()

plt.figure(figsize=(7,7))
pollutant_mean.plot(kind="pie", autopct="%1.1f%%", startangle=140, colormap="tab20")
plt.title("Contribution of Pollutants to AQI")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/pollutant_contribution.png")
plt.show()

# =============================
# 7. Heatmap → AQI by City and Month
# =============================
heatmap_data = combined_df.groupby(["City","Month"])["AQI"].mean().unstack()

plt.figure(figsize=(12,8))
sns.heatmap(heatmap_data, cmap="Reds", annot=False)
plt.title("Heatmap of AQI Levels by City and Month")
plt.xlabel("Month")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("charts/aqi_heatmap.png")
plt.show()

print("✅ All charts saved in 'charts/' directory.")
