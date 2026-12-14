
import pandas as pd

df = pd.read_csv("data.csv")


#Q1) Extract First Name of Each Political Leader
print("Q1) Extract First Name of Each Political Leader")

df["leader_first_name"] = df["political_leader"].str.split().str[0]
print(df[["political_leader", "leader_first_name"]])


#Q2) Extract Four Digit Year from Political Leader
print("Q2) Extract Four Digit Year from Political Leader")

df["power_start_year"] = pd.to_numeric(
    df["political_leader"].str.extract(r"(\d{4})")[0],
    errors="coerce"
)
print(df[["political_leader", "power_start_year"]])


#Q3) Calculate Years in Power Using 2026
print("Q3) Calculate Years in Power Using 2026")

df["years_in_power"] = 2026 - df["power_start_year"]
print(df[["political_leader", "years_in_power"]])


#Q4) Create Leader Experience Category
print("Q4) Create Leader Experience Category")

df["leader_experience"] = pd.cut(
    df["years_in_power"],
    bins=[-float("inf"), 5, 10, float("inf")],
    labels=["Beginner", "Intermediate", "Experienced"],
    right=False
)

df.loc[df["years_in_power"].isna(), "leader_experience"] = pd.NA
print(df[["political_leader", "years_in_power", "leader_experience"]])


#Q5) Display Billionaire Records Where Country is India
print("Q5) Display Billionaire Records Where Country is India")

india_billionaires = df[df["country_long"].str.lower() == "india"]
print(india_billionaires)


#Q6) Count Billionaire Records in Each Continent
print("Q6) Count Billionaire Records in Each Continent")

continent_count = df["continent"].value_counts()
print(continent_count)


#Q7) Find Top 5 Countries by Billionaire Record Count
print("Q7) Find Top 5 Countries by Billionaire Record Count")

top_countries = df["country_long"].value_counts().head(5)
print(top_countries)


#Q8) Create is_top_10_military Column
print("Q8) Create is_top_10_military Column")

df["is_top_10_military"] = (
    pd.to_numeric(df["military_rank"], errors="coerce")
    .between(1, 10)
    .fillna(False)
    .astype(int)
)

print(df[["military_rank", "is_top_10_military"]])


#Q9) Find Leaders Whose Current Tenure Started After 2020
print("Q9) Find Leaders Whose Current Tenure Started After 2020")

leaders_after_2020 = df[df["power_start_year"] > 2020]
print(leaders_after_2020)


#Q10) Find Continent with Lowest Average Military Rank
print("Q10) Find Continent with Lowest Average Military Rank")

avg_military_rank = df.groupby("continent")["military_rank"].mean()
lowest_rank_continent = avg_military_rank.idxmin()

print("Average Military Rank:")
print(avg_military_rank)
print("Continent with Lowest Average Military Rank:", lowest_rank_continent)


#Q11) Create City Country Column
print("Q11) Create City Country Column")

df["city_country"] = (
    df["city"].fillna("").astype(str) + ", " +
    df["country_long"].fillna("").astype(str)
).str.strip(", ")

print(df[["city", "country_long", "city_country"]])


#Q12) Count Unique Political Leader Names
print("Q12) Count Unique Political Leader Names")

unique_leaders = df["political_leader"].nunique()
print("Number of Unique Political Leaders:", unique_leaders)


#Q13) Display Records Where Currency is USD
print("Q13) Display Records Where Currency is USD")

usd_records = df[df["currency"].str.upper() == "USD"]
print(usd_records)


#Q14) Create Leader Tenure Group
print("Q14) Create Leader Tenure Group")

df["leader_tenure_group"] = pd.cut(
    df["years_in_power"],
    bins=[-float("inf"), 5, 10, float("inf")],
    labels=["Short", "Medium", "Long"],
    right=False
)

df["leader_tenure_group"] = (
    df["leader_tenure_group"].cat.add_categories(["Unknown"]).fillna("Unknown")
)

print(df[["political_leader", "years_in_power", "leader_tenure_group"]])


#Q15) Export Final Engineered Dataset to CSV
print("Q15) Export Final Engineered Dataset to CSV")

df.to_csv("final_engineered_dataset.csv", index=False)

print("Dataset Exported Successfully!")
print("File Name: final_engineered_dataset.csv")
