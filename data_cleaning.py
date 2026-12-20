import time
import numpy as np
import pandas as pd

# 1. Load Titanic dataset
print("LOADING TITANIC DATASET")

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
df = pd.read_csv(url)

print("\nOriginal Dataset:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

# 2. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 3. Remove duplicates
print("\nREMOVING DUPLICATES")
print("Before:", df.duplicated().sum())

df = df.drop_duplicates()

print("After:", df.duplicated().sum())

# 4. Handle missing values
print("\nHANDLING MISSING VALUES")

df["age"] = df["age"].fillna(df["age"].median())
df["fare"] = df["fare"].fillna(df["fare"].median())
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
df["embark_town"] = df["embark_town"].fillna(df["embark_town"].mode()[0])

df = df.drop(columns=["deck"])

print("Missing values after cleaning:")
print(df.isnull().sum())

# 5. Correct data types
print("\nDATA TYPE CONVERSION")

df["sex"] = df["sex"].astype("category")
df["embarked"] = df["embarked"].astype("category")

print(df.dtypes)

# 6. Filter data
print("\nFILTERING DATA")

survivors = df[df["survived"] == 1]
print(survivors.head())

# 7. Sort data
print("\nSORTING DATA")

print(df.sort_values(by="age", ascending=False)[
    ["age", "sex", "fare"]
].head(10))

# 8. Group and aggregate
print("\nGROUPING AND AGGREGATION")

summary = df.groupby("sex", observed=True).agg(
    average_age=("age", "mean"),
    average_fare=("fare", "mean"),
    total_passengers=("survived", "count"),
    survived=("survived", "sum")
)

print(summary)

# 9. NumPy vectorization vs Python loop
print("\nNUMPY VECTORIZATION VS PYTHON LOOP")

fares = df["fare"].to_numpy()

start = time.perf_counter()
vectorized_result = fares * 2
vectorized_time = time.perf_counter() - start

start = time.perf_counter()
loop_result = []
for fare in fares:
    loop_result.append(fare * 2)

loop_time = time.perf_counter() - start

print("Vectorized result:", vectorized_result[:10])
print("Loop result:", loop_result[:10])
print("Vectorized time:", vectorized_time)
print("Loop time:", loop_time)

# 10. Export cleaned data
df.to_csv("cleaned_titanic.csv", index=False)
summary.to_csv("titanic_summary.csv")

print("\nEXPERIMENT COMPLETED SUCCESSFULLY")