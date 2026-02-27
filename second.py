import pandas as pd
df=pd.read_excel("excel_demo.xlsx")
print(df)
print("\nTOTAL:",len(df))
print("Pass count:",(df["RESULT"].str.lower()=="pass").sum())
print("Fail count:",(df["RESULT"].str.lower()=="fail").sum())
print("Class average:",df["AVG"].mean())
df["RANK"]=df["TOTAL"].rank(ascending=False,method='dense')
df=df.sort_values("RANK")
print(df)
df.to_excel("Student_with_rank.xlsx",index=False)



