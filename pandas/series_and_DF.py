# single dim
import pandas as pd
s=pd.Series([1,2,3,4,5])
print(s)

# multi dim
data ={"Name":["John","Smith","Alice"],
               "Dept":["CSE","ECE","IT"],
               "AGE":[25,45,46],
               "Salary":[49000,34500,50000]
}               
df = pd.DataFrame(data)
print(df)
print(df.head(1)) #display first row only
print(df.tail(2)) #diaplay last row only
print(df.info()) #summary of the data
print(df.describe()) #statistical details
print(df.loc[0]) # similar as index in numpy
print(df.iloc[:2]) #slicing op in pandas
new = df.drop("AGE",axis=1) #axis=1 mmmmeans column
print(new)
new = df.drop(2,axis=0) #means row
print(new)
print(df.sort_values("AGE")) # sort the list in the order
print(df.groupby("Dept")["AGE"].mean()) #group operations
print(df.isnull()) #returns true(null)/false(isnull) table
#fillna = missing values replaced
df.insert(2,"Bonus",df["Salary"] * 0.10) #insert the value
print(df)
df["New Salary"]= df["Salary"].apply(lambda x: x+500) #without defing the func name so instead of use lambdapip
print(df)
'''
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 3 entries, 0 to 2
Data columns (total 2 columns):
 #   Column  Non-Null Count  Dtype
---  ------  --------------  -----
 0   Name    3 non-null      object
 1   Dept    3 non-null      object
dtypes: object(2)
memory usage: 180.0+ bytes
None
'''