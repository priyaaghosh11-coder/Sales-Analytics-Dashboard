import matplotlib.pyplot as plt
import pandas as pd


#load dataset
df=pd.read_csv('sales_data.csv')

#convert date to datetime
df['date']=pd.to_datetime(df['Date'])

#calculate revenue
df['revenue']=df['Quantity']*df['Unit_Price']*(1-df['Discount'])

#monthly revenue
df['month']=df['date'].dt.to_period('M')
monthly_revenue=df.groupby('month')['revenue'].sum()

#product revenue bar chart
product_revenue=df.groupby('Product')['revenue'].sum()

#regional revenue bar chart
regional_revenue=df.groupby('Region')['revenue'].sum()

#combined sales data analytics
fig,ax=plt.subplots(2,2,figsize=(14,9))

#1 monthly revenue
ax[0,0].plot(monthly_revenue.index.astype(str),monthly_revenue.values,
         marker='o')
ax[0,0].set_title('monthly revenue analysis')
ax[0,0].set_xlabel('month')
ax[0,0].set_ylabel('revenue in ₹')

#2 product revenue
ax[0,1].bar(product_revenue.index,product_revenue.values)
ax[0,1].set_title('revenue by product')
ax[0,1].set_ylabel('revenue in ₹')

# regional revenue
ax[1,0].bar(regional_revenue.index,regional_revenue.values)
ax[1,0].set_title('revenue by region')
ax[1,0].set_ylabel('revenue in ₹')

#4 quantity sold by product
product_quantity=df.groupby('Product')['Quantity'].sum()

ax[1,1].bar(product_quantity.index,product_quantity.values)
ax[1,1].set_title('rquantity sold by product')
ax[1,1].set_ylabel('units sold')    

fig.suptitle('Sales Analytics Dashboard',
             fontsize=16,fontweight='bold')


plt.tight_layout()
plt.show()

