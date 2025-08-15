import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np 
from collections import Counter as cnt
f=pd.read_csv("csv_north_india_beauty_sales.csv")
# print(f.columns)
# p=f["Category"]
# t=np.array(p)
# cnt=Counter(t)
# q=list(cnt.keys())
# print(q)
# o=list(cnt.values())
# print(o)
# plt.bar(q,o,color=['red','pink','Gray','yellow','orange'])
# plt.title("product_category")
# plt.ylabel("number of product")
# plt.grid(True)
# plt.show()

# l=f['City']
# k=np.array(l)
# cunt=Counter(k)
# h=list(cunt.keys())
# print(h)
# d=list(cunt.values())
# print(d)
# plt.pie(d,labels=h,colors=["red","green","pink","skyblue","blue"],autopct="%1.1f%%")
# plt.show()

# p=f.groupby('Category')['Quantity_Sold'].mean()
# label=p.index
# print(label)
# size=p.values
# print(size)
# plt.pie(size,labels=label,colors=['red','pink','orange','Gray','blue'],autopct="%1.1f%%")
# plt.show()

f['Revenue']=f['Price']*f['Quantity_Sold']


# g=f['Brand']
# arr=np.array(g)
# cnt=Counter(arr)
# k=list(cnt.keys())
# print(k)
# l=list(cnt.values())
# print(l)
# plt.figure(figsize=(5,8))
# plt.bar(k,l,color='green')
# plt.title('number of brand name')
# plt.xticks(rotation=45)
# plt.ylabel('count of brands')
# for i in range(14):
#     plt.annotate(f'{l[i]}',(k[i],l[i]),textcoords='offset points',xytext=(0,5),ha='center')
# plt.show()

# p=f.groupby('Brand')['Revenue'].sum()
# print(p)
# brand=p.index
# revenue=p.values
# color=['yellow','cyan','magenta','pink','brown','grey','lime','navy', 'gold', 'olive', 'maroon', 'teal', 'indigo', 'coral']
# plt.pie(revenue,labels=brand,colors=color,autopct="%1.2f%%")
# plt.title("revenue of per brand")
# plt.show()


# r=f.groupby("Category")['Rating'].mean()
# print(r)
# category=r.index
# print(category)
# rating=r.values
# color=['cyan','coral','lime','teal','indigo']
# plt.figure()
# plt.pie(rating,labels=category,colors=color,autopct="%1.4f%%")
# plt.title("avg of each category")
# plt.show()




# t=f.groupby('City')['Revenue'].max()
# print(t)
# city=t.index
# maximum=t.values
# clr=['pink','teal','lime','coral']
# plt.bar(city,maximum,color=clr)
# plt.title("maximum of revenue of city")
# for i in range(5):
#     plt.annotate(f"({city[i]},{maximum[i]})",
#                  (city[i],maximum[i]),
#                  textcoords='offset points',xytext=(0,10),
#                  ha='center'
#                  )
# plt.yticks([0,10000,20000,30000,40000,50000,60000,70000,72000,74000,76000])    
# plt.xlabel("city name") 
# plt.ylabel("maximum sales of city ")   
# plt.legend()
# plt.show()


#. What is the age group of most customers?
# print(f['Customer_Age'].value_counts().idxmax())



# What is the age group of most customers?

# p=f['Customer_Age']
# t=np.array(p)
# cnt=Counter(t)
# comman=list(cnt.keys())
# age_number=[int(age) for age in comman]
# print(age_number)
# number=list(cnt.values())
# print(number)
# plt.bar(age_number,number,color=['pink','teal','yellow'])
# plt.xlabel("number of age")
# plt.ylabel("count of age number")
# plt.grid(True)
# plt.show() 




# Q5. Which product has the highest revenue?
# g=f.groupby('Product_Name')['Revenue'].value_counts().idxmax()
# Product_Name , Revenue =g
# print(f"Product: {Product_Name}, Revenue: {float(Revenue)}")


# Q.6 Top 5 brands by total quantity sold?
# p=f.groupby('Brand')['Quantity_Sold'].sum()   
# print(p)
# r=p.sort_values(ascending=False)
# top_5=r.head(5)
# brand_name=top_5.index
# quantity=top_5.values
# plt.figure(figsize=(8,5))
# plt.bar(brand_name,quantity,color=['red','pink','coral','maroon','skyblue'])
# plt.xlabel("top five brand name")
# plt.ylabel("top 5 quqntity value")
# plt.title("top 5 brand with total quantity")
# plt.yticks([5000,10000,15000,20000,25000,30000])
# plt.grid(True)
# for i in range(5):
#     plt.annotate(f"({brand_name[i]},{quantity[i]})",``
#                 (brand_name[i],quantity[i]),
#                  textcoords="offset points",xytext=(0,10),
#                 ha='center')
# plt.show()

# pr=f.groupby('Category')['Price'].mean().round(3)
# print(pr)
# category=pr.index
# avg_price=pr.values
# plt.figure()
# plt.bar(category,avg_price,color=['teal','coral','pink','olive','green'])
# plt.title("Averagr price by category ")
# plt.xlabel("name of Category")
# plt.ylabel("average prive of Category")
# plt.grid(True)
# for i in range(5):
#     plt.annotate(f"({category[i]},{avg_price[i]})",
#                  (category[i],avg_price[i]),textcoords="offset points",
#                  xytext=(0,3),ha='center')
# plt.show()


# Top city by revenue?
# pr=f.groupby('City')['Revenue'].sum()
# p=pr.sort_values(ascending=False)
# city=p.index
# revenu=p.values
# plt.figure()
# plt.bar(city,revenu,color=['skyblue','teal','coral','olive','pink'])
# plt.xticks(rotation=45)
# plt.tight_layout()
# for i in range(5):
#     plt.annotate(f"({city[i]},{revenu[i]})",
#                  (city[i],revenu[i]),textcoords=("offset points"),
#                  xytext=(0,5),ha='center')
# plt.title("top city by revenue") 
# plt.xlabel("citys name")
# plt.ylabel("revenu ")   
# plt.show()



# Q9. Which category is most popular based on quantity sold?
# p=f.groupby('Category')['Quantity_Sold'].sum()
# category=p.index
# quantity_sold=p.values
# plt.plot(category,quantity_sold,marker="*",linestyle="--",color='teal')
# plt.title("category is most popular based on quantity sold")
# plt.xlabel("category name")
# plt.ylabel("quantity_sold")
# plt.grid(True)
# plt.show()


# Q10. Which city has the lowest average rating?
# pt=f.groupby('City')['Rating'].mean().round(3)
# city=pt.index
# rating=pt.values
# plt.plot(city,rating,marker='o',linestyle='-',color="coral")
# plt.title("city has the lowest average rating")
# plt.xlabel("cities name ")
# plt.ylabel("average rating")
# plt.grid(True)
# for i in range(5):
#     plt.annotate(f"({city[i]},{rating[i]})",
#                  (city[i],rating[i]),textcoords=("offset points"),
#                  xytext=(0,5),ha='center')
# plt.show()


#Q11. Which brand has the highest average rating?

# pt=f.groupby('Brand')['Rating'].mean().round(3)
# print(pt)
# Brand=pt.index
# rating=pt.values
# plt.figure(figsize=(3,5))
# plt.plot(Brand,rating,marker='o',linestyle='-',color="coral")
# plt.title("Brand has the highest average rating")
# plt.xlabel("Brand name ")
# plt.ylabel("average rating")
# plt.grid(True)
# for i in range(14):
#     plt.annotate(f"({Brand[i]},{rating[i]})",
#                  (Brand[i],rating[i]),textcoords=("offset points"),
#                  xytext=(0,18),ha='center')
# plt.show()

# Q12. Top 3 most sold products?
# l=f['Product_Name'].value_counts().head(3)
# print(l)

# Q13. What is the average revenue per transaction?
# p=f['Revenue'].mean()
# print(p)

# Q14. Which age group has the highest revenue?
# l=f.groupby("Customer_Age")["Revenue"].sum().sort_values(ascending=False)
# print(l)

# Q15. Top 3 cities with the most sales?
# p=f.groupby('City')['Quantity_Sold'].sum().head(3)
# print(p)


# Q16. Most popular product category among young customers (<30)?
# p=f[(f['Customer_Age']<30)]
# l=p.groupby('Category')['Customer_Age'].value_counts()
# print(l)

# Q17. Total revenue generated?

# print(f['Revenue'].sum())

# Q18. Which month had the highest number of purchases?
# f['Purchase_Date']=pd.to_datetime(f['Purchase_Date'],dayfirst=True)
# pri = f['Purchase_Date'].dt.month_name().value_counts().sort_values(ascending=False).head(1)
# print(pri)


# Q19. Which brand has the lowest revenue?
# b=f.groupby('Brand')['Revenue'].sum().sort_values(ascending=True)
# Brand=b.index
# revenue=b.values
# plt.bar(Brand,revenue,color='pink')
# for i in range(14):
#     plt.annotate(f"({Brand[i]},{revenue[i]})",
#                  (Brand[i],revenue[i]),textcoords=("offset points"),xytext=(0,1),ha='center')
# plt.show()



# Q21. What is the median price of products?

# print(f.groupby('Product_Name')['Price'].median())


# Q22. What is the most frequently purchased product?
# f['Purchase_Date']=pd.to_datetime(f['Purchase_Date'],dayfirst=True)
# p=f[(f['Purchase_Date']>=pd.to_datetime('1-1-2025'))]
# l=p.groupby('Product_Name')['Purchase_Date'].count()
# print(l)

# Q23. Top 3 brands in Delhi by revenue?
# p=f[(f['City']=='Delhi')]
# pr=p.groupby(['City', 'Brand'])['Revenue'].sum()
# top_brand=pr.sort_values(ascending=False).head(5)
# print(top_brand)

# Q24. Which brand do young people (age < 25) prefer the most?
# m=f[(f['Customer_Age']<25)]
# p=m.groupby('Brand')['Customer_Age'].value_counts()
# print(p)

# Q25. Average customer age by brand?
# print(f.groupby('Brand')['Customer_Age'].mean())

# Q26. Are higher-priced products rated better?
# print(f['Rating'].mean())
# print(f['Price'].mean())

# Q27. What is the highest rating received?
# print(f['Rating'].max())

# Q28. Which brand has the most variety (number of unique products)?
# print(f.groupby('Brand')['Product_Name'].nunique().sort_values(ascending=False))

# Q29. Top 5 cities by average revenue per purchase?
# print((f.groupby(['City'])['Revenue'].mean().sort_values(ascending=False)).head(5))

# Q30. Which age has made the most    purchases?
# pr=((f.groupby(['Customer_Age'])['Purchase_Date'].count().sort_values(ascending=False)))
# print(pr.head(1))





# this code use count category respect to Delhi
# pr = f[f['City'] == 'Delhi']
# p=pr['Category'].value_counts()
# count=p.values
# product=p.index
# plt.bar(product,count,color='olive')
# plt.title('count of product in dehli',fontweight='bold')
# plt.xlabel('name of product',fontweight='bold',labelpad=20)
# plt.ylabel('count of product',fontweight='bold',labelpad=20)
# plt.xticks(rotation=45)
# plt.show()


# find revenue where city is Delhi
# pr = f[f['City'] =='Delhi']
# print(pr.groupby('Category')['Revenue'].sum())
# copied_df = pr.copy()
# copied_df.to_clipboard(index=False)



# this code use  for finding category accordingt to age 
# p=f[f['Customer_Age'].between(60,70)]
# pr=p.Category
# o=pr.value_counts()
# print(o)
# plt.bar(o.index,o.values)
# plt.title('most useable product by human their age 50 t0 60 ')
# plt.xlabel('name of product')
# plt.ylabel('count of products')
# plt.xticks(rotation=45)
# for i in range(5):
#     plt.annotate(f'{o.values[i]}',(o.index[i],o.values[i]),textcoords='offset points',xytext=(0,5),ha='center')
# plt.show()

   


# use for where rating is 5 
# p = f[f['Rating'] == 5]
# q = p['Brand']
# l = p.count()
# print(l)


# finding date , which date sell minimum product
# date = f['Purchase_Date'].value_counts().idxmin()
# filtered_df = f[f['Purchase_Date'] == date]
# category_counts = filtered_df['Category'].value_counts()
# print(category_counts)
# category = category_counts.idxmin()
# count = category_counts.min()
# print(date,category,count)