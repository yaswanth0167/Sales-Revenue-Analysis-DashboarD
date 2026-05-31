import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 
import seaborn as sns
df=pd.read_csv("dataset.csv")
print(df.head())
print(df.info())
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True)
print(df.isnull().sum())
print("Total Sales:", df['Sales'].sum())


top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False)

print(top_products.head())

import matplotlib.pyplot as plt

monthly_sales = df.groupby(df['Order Date'].dt.month)['Sales'].sum()

monthly_sales.plot(kind='line',marker='o')

plt.title("Monthly Sales Trend")

plt.xlabel("Month")

plt.ylabel("Sales")

plt.show()
df.to_csv("dataset/cleaned_sales.csv", index=False)