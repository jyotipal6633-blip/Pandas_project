import pandas as pd
coffee_data = pd.read_csv("C:\\Users\\Jyoti\\Downloads\\archive\\Coffe_sales.csv")
print(coffee_data)
# print(coffee_data.columns)
# most_sales= coffee_data.groupby(["coffee_name","Monthsort"]).max()
# print(most_sales)
# print(sum(coffee_data["money"]))
# sales_by_time = coffee_data.groupby(["Monthsort","coffee_name"])["money"].sum().reset_index().head(5).max()
# print(sales_by_time)   # 


