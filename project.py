import pandas as pd
import matplotlib.pyplot as plt

pd.set_option("display.max_columns", None)


orders = pd.read_csv("orders.csv")
products = pd.read_csv("products.csv")

print("Orders shape:", orders.shape)
print("Products shape:", products.shape)
print("\nMissing values per column:")
print(orders.isna().sum()
      

orders = orders.dropna(subset=["quantity"])
orders["quantity"] = orders["quantity"].astype(int)
orders = orders.reset_index(drop=True)


known = orders["product_id"].isin(products["product_id"])
print("\nOrder with an unknown product:")
print(orders[~known])


orders = orders[known]


both = pd.merge(orders, products, on="product_id")
both["revenue"] = both["quantity"] * both["price"]

print("\nAfter cleaning and merging:", both.shape)
print("Missing values left:", both.isna().sum().sum())


print("\nTotal revenue (TND):", both["revenue"].sum())

city_revenue = both.groupby("city")["revenue"].sum().sort_values(ascending=False)
print("\nRevenue per city:")
print(city_revenue)

print("\nRevenue per category:")
print(both.groupby("category")["revenue"].sum().sort_values(ascending=False))

print("\nTop 3 products by quantity sold:")
print(both.groupby("product")["quantity"].sum().nlargest(3))


monthly = both.groupby("month")["revenue"].sum().reindex(["Jan", "Feb", "Mar"])
drop = (monthly["Jan"] - monthly["Mar"]) / monthly["Jan"] * 100
print("\nRevenue per month (calendar order):")
print(monthly)
print(f"Drop from January to March: {drop:.0f}%")

print("\nIn Tunis only, revenue per category:")
tunis = both[both["city"] == "Tunis"]
print(tunis.groupby("category")["revenue"].sum().sort_values(ascending=False))

print("\nCustomers who spent more than 1000 TND:")
totals = both.groupby("customer")["revenue"].sum()
print(totals[totals > 1000].sort_values(ascending=False))


sousse = both[both["city"] == "Sousse"]
biggest = sousse["revenue"].max()
share = biggest / sousse["revenue"].sum() * 100
print("\nSousse orders, biggest first:")
print(sousse.sort_values("revenue", ascending=False)[["order_id", "customer", "product", "revenue"]].head(3))
print(f"Sousse without its biggest order: {sousse['revenue'].sum() - biggest} TND")



plt.figure(figsize=(8, 4))
plt.plot(monthly.index, monthly.values, marker="o", linewidth=2)
plt.title(f"Revenue fell {drop:.0f}% from January to March")
plt.xlabel("Month")
plt.ylabel("Revenue (TND)")
plt.ylim(0, monthly.max() * 1.1)   
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("monthly_revenue.png", dpi=150)


plt.figure(figsize=(8, 4))
plt.bar(city_revenue.index, city_revenue.values)
plt.title(f"Sousse leads, but {share:.0f}% of its revenue is one laptop order")
plt.xlabel("City")
plt.ylabel("Revenue (TND)")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("city_revenue.png", dpi=150)


plt.figure(figsize=(8, 4))
plt.hist(both["revenue"], bins=10, edgecolor="black")
plt.title("Most orders are under 200 TND; one 1,800 TND laptop stands alone")
plt.xlabel("Revenue per order (TND)")
plt.ylabel("Number of orders")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("order_sizes.png", dpi=150)

plt.show()   
