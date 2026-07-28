import pandas as pd

stor_info_df = pd.read_csv('store_info.csv')
trans1_df = pd.read_csv('transaction1')
trans2_df = pd.read_csv('trasnsaction2')

combine_trans_df = pd.concat([trans1_df, trans2_df], ignore_index=True)

print(combine_trans_df)


merged_trans_df = pd.merge(combine_trans_df,stor_info_df,on="StoreID")
print(merged_trans_df)

