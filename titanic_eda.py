# Titanic Data EDA — Step 1 & 2 (Load + Cleaning)
import seaborn as sns
import pandas as pd

#Loading the in built data set named 'titanic'
df = sns.load_dataset("titanic")
print(df.head())

# ---Checking the missing values ---
print("Missing values BEFORE cleaning:\n", df.isnull().sum(), "\n")

# ---Filling the missing 'age' with the median age---
median_age = df['age'].median()
df['age'].fillna(median_age, inplace=True)

# --- Filling the missing 'embarked' and 'embark_town' with mode ---
mode_embarked = df['embarked'].mode()[0]
mode_embark_town = df['embark_town'].mode()[0]

df['embarked'].fillna(mode_embarked, inplace=True)
df['embark_town'].fillna(mode_embark_town, inplace=True)

# Fix categorical assignment for deck
df['deck'] = df['deck'].cat.add_categories('Unknown')
df['deck'].fillna('Unknown', inplace=True)

# ---dropping the exact duplicates ---
df.drop_duplicates(inplace=True)

# --- Checking whether there are 0 missing values after cleaning ---
print("Missing values AFTER cleaning:\n", df.isnull().sum())
# Create folder if it doesn’t exist
import os
os.makedirs('data', exist_ok=True)
df.to_csv('data/titanic_cleaned.csv', index=False)
