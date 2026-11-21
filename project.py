import pandas as pd
import matplotlib.pyplot as plt
pd.set_option("display.max_columns", None)


orders=pd.read_csv("orders.csv")
products=pd.read_csv("products.csv")
print(orders.shape)
print(products.shape)
orders.info()
products.info()
print(orders.isna().sum())
print(orders.groupby("city").size())


orders=orders.dropna(subset=["quantity"])
orders["quantity"]=orders["quantity"].astype(int)
orders=orders.reset_index(drop=True)
print(orders.shape)
print(orders.isna().sum())


known=orders["product_id"].isin(products["product_id"])
print(orders[~known])
orders=orders.drop(orders[orders["product_id"]=="P99"].index)
both=pd.merge(orders,products,on="product_id" )
both["revenue"]=both["quantity"]*both["price"]
print(both.shape)


print(both["revenue"].sum())
print(both.groupby("city")["revenue"].sum().sort_values(ascending=False))
print(both.groupby("category")["revenue"].sum().sort_values(ascending=False))
print(both.groupby("product")["quantity"].sum().sort_values(ascending=False).head(3))
print(both[both["city"]=="Tunis"].groupby("category")["revenue"].sum().sort_values(ascending=False))
tot=both.groupby("customer")["revenue"].sum()
print(tot[tot>1000])

sousse=both[both["city"]=="Sousse"]
print(sousse.sort_values("revenue",ascending=False).head(3))
print(sousse["revenue"].sum()-sousse["revenue"].max())
monthly=both.groupby("month")["revenue"].sum().reindex(["Jan","Feb","Mar"])
revenue_city=both.groupby("city")["revenue"].sum().sort_values(ascending=False)
plt.plot(monthly.index,monthly.values,marker="o")
plt.ylim(0, 5500)
plt.title("revenue per month")
plt.xlabel("month")
plt.ylabel("revenue(TND)")
plt.savefig("revenue_per_month")
plt.show()
plt.bar(revenue_city.index,revenue_city.values)
plt.title("revenue per city")
plt.xlabel("city")
plt.ylabel("revenue(TND)")
plt.savefig("revenue_per_city")
plt.show()
plt.hist(both["revenue"],bins=10,edgecolor="black")
plt.title("how big are the orders")
plt.xlabel("revenue per order(TND)")
plt.ylabel("how many orders")
plt.savefig("order_sizes")
plt.show()