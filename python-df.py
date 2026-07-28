import pandas as pd
#create empty dataframe
df = pd.DataFrame()

#create a new column with data 
df["SQL"] = [78, 89, 90]

df["python"] = [68, 78, 99]

# insert new row
df.loc[len(df)] = [78, 89]

print(df)

print('===================================')

data = {
     'apples sales': [3,2,0,1,9,6,3,2,7],
       'oranges sales': [0,3,7,2,2,5,8,7,1] 
           }


idx = ['2000', '2001', '2002', '2003', '2004','2005', '2006', '2007', '2008']

sales_df = pd.DataFrame(data, index=idx)

print(sales_df)
print(sales_df.shape)
print(sales_df.dtypes)
print(type(sales_df["apples sales"]))

# Index Object
print(sales_df.index)
print(sales_df.index[0])
print(sales_df.index[-1])
print(sales_df.index.values)
print(sales_df.index.to_list())

print('===============CSV File======================')
employee_df = pd.read_csv('./data/employee.csv')
# employee_df = pd.read_csv('./data/employee.csv', index_col=0)

print(employee_df)
print(employee_df.info())

print('===============JSON File======================')

cars_df = pd.read_json('./data/cars.json')


print(cars_df)
print(cars_df.info())

print('===============Describe======================')
print(cars_df.describe())
# print(cars_df.describe(include='all'))

print('===============Column Attribute======================')
# Create DataFrame from a dictionary
student_dict = {
    'Name': ['Joe', 'Nat', 'Harry'],
    'Age': [20, 21, 19],
    'Marks': [85.10, 77.80, 91.54]
}

student_df = pd.DataFrame(student_dict)

# Get the column names as a Pandas Index object
columns_index = student_df.columns
print("Columns (Index):", columns_index)

# Get the label of the first column
first_column = student_df.columns[0]
print("First Column Name:", first_column)

# Get the column names as a list
columns_list = student_df.columns.tolist()
print("Columns (List):", columns_list)

# ============= Access the column data =====================
# select a single column
print(student_df["Name"])

# select multiple column
print(student_df[["Name", "Age"]])


print(student_df["Age"].value_counts())

print(cars_df['MPG'].value_counts(ascending=True))
print(cars_df['MPG'].value_counts())

# turn a series to a list
print(student_df["Marks"].values.tolist())

print(cars_df.head(10))
print(cars_df.tail(10))

print(cars_df.to_string())



print('============= Rename function =====================')

technologies = ({
    'Courses':["Spark","PySpark","Hadoop","Python","Pandas","Oracle","Java"],
     'Fee' :[20000,25000,26000,22000,24000,21000,22000],
     'Duration':['30day', '40days' ,'35days', '40days', '60days', '50days', '55days']
     })


df = pd.DataFrame(technologies)
print(df.columns)

# Rename a Single Column
df2 = df.rename(columns = {'Courses':'Courses_Name', "Fee": "Course_Fee"}) # rename the column from Courses to Courses_Name.

print(df2.columns)

print("================================")

df["Available"] = False
print(df["Available"])

# df.insert(1, 'Available', False)
df = df.assign(Available=True)
print(df)


print(df["Available"])
# print(df["Available"].values)

print(df)

# ================== Sort Values =========================
print(df.sort_values("Courses"))
print(df.sort_values(by=["Courses"]))
print(df.sort_values(by=["Courses", "Fee"]))

