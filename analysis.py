import pandas as pd

#load dataset
df=pd.read_csv('sales_data.csv')
df['revenue']=df['Quantity']*df['Unit_Price']*(1-df['Discount'])

df['Date']=pd.to_datetime(df['Date'])
df['Month']=df['Date'].dt.to_period('M')

monthly_revenue=df.groupby('Month')['revenue'].sum()
product_revenue=df.groupby('Product')['revenue'].sum()
regional_sales=df.groupby('Region')['revenue'].sum()

#exporting analysis to excel
with pd.ExcelWriter('sales_analysis_report.xlsx') as writer:

    df.to_excel(
        writer, sheet_name='Sales Data',index=False)

    monthly_revenue.to_frame().to_excel(
        writer,sheet_name='Monthly revenue'
    )

    product_revenue.to_frame().to_excel(
        writer,sheet_name='product revenue')

    regional_sales.to_frame().to_excel(
        writer,sheet_name='regional revenue'
    )

print('\nExcel Report Created Successfully!')

