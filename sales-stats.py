import pandas as pd

trans1_df = pd.read_csv('transaction1')
trans2_df = pd.read_csv('transaction2')


# print(trans1_df)
# print(trans2_df)

combine_trans_df = pd.concat([trans1_df, trans2_df], ignore_index=True)

print(combine_trans_df)



category_group = combine_trans_df.groupby("Category")
print(category_group)
print(category_group.get_group("Home"))
print(category_group.get_group("Electronics"))


# Group and aggreate data 
category_stats = combine_trans_df.groupby("Category")["SalesAmount"].agg(["sum", 'mean', "median"])
category_stats.columns = ["Total Sales", "Average", "Middle"]
print(category_stats)

#Pivot Table
store_stats = combine_trans_df.pivot_table("SalesAmount", "StoreID", aggfunc=["count", "sum"])
print(store_stats)


# Sort data by date and store id
# print(combine_trans_df)
combine_trans_df = combine_trans_df.sort_values(by=["StoreID", "Date"])
# print(combine_trans_df)

print('\n', "===============CUMSUM==================")
# combine_trans_df["Cumulative_Sales"] = combine_trans_df.groupby("StoreID")["SalesAmount"].cumsum()
combine_trans_df["Cumulative_Sales"] = combine_trans_df.groupby("StoreID")["SalesAmount"].cumsum()
print(combine_trans_df)


print('\n', "===============Transform==================")
combine_trans_df["Total"] = combine_trans_df.groupby("StoreID")["SalesAmount"].transform("sum")
print(combine_trans_df)

print('\n', "===============DIFF==================")
combine_trans_df["Trend"] = combine_trans_df.groupby("StoreID")["SalesAmount"].diff()
print(combine_trans_df)

category_group = combine_trans_df.groupby("Category")
print(category_group.get_group("Home"))
