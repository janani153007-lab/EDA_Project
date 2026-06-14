import pandas as pd

data = {"Name": ["Janani ","Priya","Chandra"],"Marks": [85,90,78]}
df = pd.DataFrame(data)
print(df)
print("\naverage Marks:",df["Marks"].mean())
