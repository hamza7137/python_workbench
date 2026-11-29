# Pandas

'''
What is Pandas?

Pandas is a Python library used for working with data sets.

It has functions for analyzing, cleaning, exploring, and manipulating data.

The name "Pandas" has a reference to both "Panel Data", and "Python Data Analysis" 
and was created by Wes McKinney in 2008.

Why Use Pandas?

Pandas allows us to analyze big data and make conclusions based on statistical theories.

Pandas can clean messy data sets, and make them readable and relevant.

Relevant data is very important in data science.

What Can Pandas Do?

Pandas gives you answers about the data. Like:

1. Is there a correlation between two or more columns?
2. What is average value?
3. Max value?
4. Min value?
'''

import pandas as pd

# Dataframe

'''
A Pandas DataFrame is a two-dimensional table-like structure in Python where data is arranged 
in rows and columns. 

It’s one of the most commonly used tools for handling data and makes it easy to organize, 
analyze and manipulate data. It can store different types of data such as numbers, 
text and dates across its columns. The main parts of a DataFrame are:

Data: Actual values in the table.
Rows: Labels that identify each row.
Columns: Labels that define each data category.
'''

print("---------------------------------")

df = pd.read_csv("avengers_data.csv")
print(df)

print("---------------------------------")

print(df.head())  # Default top 5 elements

print("---------------------------------")

print(df.head(10)) # Top 10 elements

print("---------------------------------")

print(df.tail(3)) # Last 3 elements

print("---------------------------------")

print(df.shape)  # RowsxColumns Structure of the DataFrame

print("---------------------------------")

print(df.columns)

print("---------------------------------")

print(df.dtypes)

print("---------------------------------")

print(df.info())

print("---------------------------------")

print(df.describe())

print("---------------------------------")

print(df["name"]) # Accessing a single column

print("---------------------------------")

print(df[["name", "role", "status"]]) # Accessing multiple columns

print("---------------------------------")

print(df[["name", "success_rate"]].head()) # First 5 rows of selected columns

print("---------------------------------")

heroes = df[df["role"] == "Hero"]
print(heroes)

print("---------------------------------")

available = df[df["status"] == "Available"]
print(available[["name", "status", "team"]])

print("---------------------------------")

elite = df[df["success_rate"] > 90]
print(elite[["name", "success_rate"]])

print("---------------------------------")

available_heroes = df[(df["role"] == "Hero") & (df["status"] == "Available")]
print(available_heroes[["name", "team"]])

print("---------------------------------")

print(df[(df["role"] == "Villain") | (df["status"] == "Injured")]
      [["name", "role", "status"]])

print("---------------------------------")

print(df.isnull().sum()) # Count of missing values per column

print("---------------------------------")

df["age"] = df["age"].fillna(df["age"].mean())
df["success_rate"] = df["success_rate"].fillna(df["success_rate"].mean())
df["energy_output"] = df["energy_output"].fillna(df["energy_output"].mean())
df["missions"] = df["missions"].fillna(0)
df["team"] = df["team"].fillna("Unknown")

print("\n===== After filling missing values =====")
print(df.isnull().sum())
print(df)

# ── Sorting ───────────────────────────────────────────────────────────────────
print("\n===== Sort by success_rate descending =====")
print(df.sort_values("success_rate", ascending=False)
      [["name", "success_rate"]])

# print("\n===== Sort by team, then missions =====")
print(df.sort_values(["team", "missions"], ascending=[
      True, False])[["name", "team", "missions"]])

# ── Adding & Modifying Columns ────────────────────────────────────────────────
print("\n===== New column: combined_score =====")
df["combined_score"] = (df["success_rate"] + df["energy_output"]) / 2
print(df[["name", "success_rate", "energy_output", "combined_score"]])

# ── Grouping & Aggregation ────────────────────────────────────────────────────
print("\n===== Average success_rate by role =====")
print(df.groupby("role")["success_rate"].mean())

print("\n===== Aggregation by team =====")
print(df.groupby("team").agg(
    total_members=("name", "count"),
    avg_success=("success_rate", "mean"),
    total_missions=("missions", "sum")
))

print("\n===== Status value counts =====")
print(df["status"].value_counts())

# ── Useful Column Operations ──────────────────────────────────────────────────
print("\n===== Unique roles =====")
print(df["role"].unique())

print("\n===== Number of unique teams =====")
print(df["team"].nunique())

print("\n===== Is Thanos in the data? =====")
print("Thanos" in df["name"].values)

print("\n===== After rename =====")
df.rename(columns={"success_rate": "success_%",
          "energy_output": "energy"}, inplace=True)
print(df.columns)

print("\n===== After dropping combined_score =====")
df.drop(columns=["combined_score"], inplace=True)
print(df.columns)

print("\n===== Reset index after filter =====")

available = df[df["status"] == "Available"].reset_index(drop=True)
available = df[df["status"] == "Available"]
print(available)

# ── loc and iloc ──────────────────────────────────────────────────────────────
print("\n===== loc: first row =====")
print(df.loc[0])

print("\n===== loc: name of row 0 =====")
print(df.loc[0, "name"])

print("\n===== loc: rows 0-3, name and status =====")
print(df.loc[0:3, ["name", "status"]])

print("\n===== iloc: first row =====")
print(df.iloc[0])

print("\n===== iloc: row 0, column 1 =====")
print(df.iloc[0, 1])

print("\n===== iloc: first 3 rows, first 3 columns =====")
print(df.iloc[0:3, 0:3])  # What should be the output shape

# ── Save cleaned data ─────────────────────────────────────────────────────────
df.to_csv("avengers_clean.csv", index=False)
print("\nSaved to avengers_clean.csv")