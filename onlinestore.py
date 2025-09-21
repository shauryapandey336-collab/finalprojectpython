import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# step-1 : load data 
df=pd.read_excel("OnlineStoreSales for pyhton.xlsx")
print("Data Head :\n",df.head())

# step-2: Data cleaning 
#..............................................................
# check for null value 
print("\nMissing values:\n",df.isnull().sum())

# create revenue column 
df['Revenue']=df['Price']*df['Quantity']
print(df['Revenue'])

# step 3:Basic statitics 
#............................................................
print("\nDiscriptive Statistics:\n",df.describe())
print("\nCategory Counts:\n",df['Category'].value_counts())
print("\nRegion counts:\n",df['Region'].value_counts())


# step-4 visualization 
# --------------------------------------
# 1.Total sales per category 
plt.figure(figsize=(8,5))
category_sales=df.groupby('Category')['Revenue'].sum().reset_index()
sns.barplot(x='Category',y='Revenue',data=category_sales,palette='Blues_d')
plt.title("total sales per category")
plt.ylabel("Revenue")
plt.xlabel("Category")
plt.tight_layout()
plt.show()

# 2. Monthly Sales Trend
plt.figure(figsize=(8,5))
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month
monthly_sales = df.groupby('Month')['Revenue'].sum().reset_index()

sns.lineplot(x='Month', y='Revenue', data=monthly_sales, marker='o', color='green')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

df['Date'] = pd.to_datetime(df['Date'])

# Group by Date
daily_sales = df.groupby('Date')['Total Sales'].sum().reset_index()

# Plot daily sales trend
plt.figure(figsize=(10,5))
sns.lineplot(x='Date', y='Total Sales', data=daily_sales, marker='o', color='blue')
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 3. Region-wise Sales
plt.figure(figsize=(8,5))
region_sales = df.groupby('Region')['Revenue'].sum().reset_index()

sns.barplot(x='Region', y='Revenue', data=region_sales, palette='Set2')
plt.title("Region-wise Sales")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# 4. Top 5 Products by Revenue
plt.figure(figsize=(8,5))
top_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(5).reset_index()

sns.barplot(x='Product', y='Revenue', data=top_products, palette='Reds_d')
plt.title("Top 5 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# 5. Scatter Plot: Price vs Quantity
plt.figure(figsize=(8,5))
sns.scatterplot(
    x='Price', 
    y='Quantity', 
    hue='Category', 
    size='Total Sales',      # use Total Sales instead of Revenue
    sizes=(50,200), 
    data=df, 
    palette='Set1'
)
plt.title("Price vs Quantity (Total Sales represented by size)")
plt.xlabel("Price")
plt.ylabel("Quantity")
plt.tight_layout()
plt.show()

# 6. Correlation Heatmap
plt.figure(figsize=(6,5))
numeric_cols = ['Price','Quantity','Revenue']
corr = df[numeric_cols].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()