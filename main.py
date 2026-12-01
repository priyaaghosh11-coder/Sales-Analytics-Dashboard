import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

#load dataset
df=pd.read_csv('sales_data.csv')

#display first five rows
print(df.head())

#dataset dimensions
print('\ndataset shape:', df.shape)
print('\ndataset information:', df.info())
print('\nstatistical summary:',df.describe())

print('\nmissing values:',df.isnull().sum())
print('\nduplicate rows:',df.duplicated().sum())
print('\ncolumn names:',df.columns)

#calculate revenue for each order
df['revenue']=df['Quantity']*df['Unit_Price']*(1-df['Discount'])

print('\nrevenue per order:',df[['Order_ID','Product','revenue']])

total_revenue=df['revenue'].sum()
print('\ntotal revenue:')
print('₹',total_revenue)

average_order_value=df['revenue'].mean()
print('\naverage order value:')
print('₹',average_order_value)

highest_order=df.loc[df['revenue'].idxmax()]
print('\nhighest revenue order:')
print(highest_order)

#revenue by product
product_revenue=df.groupby('Product')['revenue'].sum()
print('\nrevenue by product:')
print(product_revenue.sort_values(ascending=False))

#quantity sold by product
product_quantity=df.groupby('Product')['Quantity'].sum()
print('\nquantity sold by product:')
print(product_quantity.sort_values(ascending=False))

#best selling product
best_selling_product=product_quantity.idxmax()
print('\nbest selling product:',best_selling_product)

#regional sales analysis
regional_sales=df.groupby('Region')['revenue'].sum()
print('\nregional sales analysis:')
print(regional_sales.sort_values(ascending=False))

#convert date column to datetime
df['Date']=pd.to_datetime(df['Date'])

#extract month from date
df['Month']=df['Date'].dt.to_period('M')

#calculate monthly revenue
monthly_revenue=df.groupby('Month')['revenue'].sum()
print('\nmonthly revenue:')
print(monthly_revenue)

#find the month with highest revenue
best_month=monthly_revenue.idxmax()
highest_month_revenue=monthly_revenue.max()

print('\nbest performing month:')
print(best_month)

print('revenue:')
print('₹',highest_month_revenue)

#regional quantity analysis

regional_quantity=df.groupby('Region')['Quantity'].sum()
print('\nquantity sold by region:')
print(regional_quantity.sort_values(ascending=False))

#find the region with the highest quantity sold
best_region=regional_quantity.idxmax()
print('\nbest region by quantity sold:')
print(best_region)

