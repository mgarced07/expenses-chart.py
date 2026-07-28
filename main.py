import pandas as pd
import numpy as np

# print(pd.__version__)
# print(np.__version__)


# series1 = pd.Series([1,2,3,4,5])
series1 = pd.Series([1,2,3,4,5], index=['A', 'B', 'C', 'D', 'E'])

print(series1)
print(series1[1:3])

#Numpy Array
arr = np.arange(10,20)
series2 = pd.Series(arr)

print(series2)
print(series2[5:])

