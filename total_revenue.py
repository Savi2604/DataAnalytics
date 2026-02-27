import pandas as pd
df=pd.read_excel("car_sales.xlsx")
print(df)
print(df["TotalRevenue"].sum()) #total revenue
print(df["UnitsSold"].sum()) #total units sold


