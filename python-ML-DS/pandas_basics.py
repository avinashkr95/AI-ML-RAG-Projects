import pandas as pd

s = pd.Series([10, 20, 30], index = ["a",  "b", "c"])
print(s)

data = {"Name": ["Alice", "Bob"], "Age": [25, 30]}

df = pd.DataFrame(data)
print(df)

# Reading data from csv ane excel

df = pd.read_csv("Data.csv")
df = pd.read_excel("Data.xlsx")

df.to_csv("Data.csv") # To dave dataframe to csv
df.to_excel("Data.xlxs", index=False) # To dave dataframe to excel. If we set index false then it will not add nay additonal column


# bAsic Datafra,e operations


#Viewing Data
print(df.head()) #Print first 5 rows but you can specify also how many rows you want like head(10)
print(df.tail()) # print last 5 rows. Also you can do tail(10)
print(df.info()) # to get the info of a dataframe
print(df.describe()) # To get the statistical summery

# Slecting and indexing
print(df["Name"]) # Just give you name column
print(df[["Name", "Age"]]) # Selecting multiple columns
print(df[df["Age"]>25]) # Selecting age greater than 25

print(df.iloc[0]) # Getting first row by position/index.) is the index
print(df.iloc[:, 0]) # First Column By Position/index

print(df.loc[0])
print(df.loc[:, "Name"]) # get by label
