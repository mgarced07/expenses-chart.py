import pandas as pd

df = pd.read_csv('employee.csv')

# ===== Access columns =====
print(df[["Name", "Age"]])

df["newCol"] = False

print(df)
# ==== Access rows and columns =====

# iloc works as list index
print(df.iloc[1:4])

#      [rows:rows, columns:column]
print(df.iloc[1:5, 1:3])

# print(df.loc[1:5, "Name": "Weight"])


# ===== Working with Missing Values =====
print(df)

print(df.isnull())

df["Age"] = df["Age"].fillna(18)
df["Salary"] = df["Salary"].fillna(20000)

print(df)