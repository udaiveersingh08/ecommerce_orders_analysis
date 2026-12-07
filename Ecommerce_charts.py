import pandas as pd 
import matplotlib.pyplot as plt 
udaiveersingh = pd.read_csv("ecommerce_orders.cleaned.csv")
print(udaiveersingh.shape)
print(udaiveersingh.describe())
print(udaiveersingh.columns)


import pandas as pd
import matplotlib.pyplot as plt

# Import CSV
udaiveersingh = pd.read_csv("ecommerce_orders.cleaned.csv")

# Data Information
print(udaiveersingh.shape)
print(udaiveersingh.describe())
print(udaiveersingh.columns)

product_sales = udaiveersingh.groupby("product")["net_sales"].sum()

city_sales = udaiveersingh.groupby("city")[["net_sales","quantity"]].sum()

category_average = udaiveersingh.groupby("category")["net_sales"].mean()

payment_sales = udaiveersingh.groupby("payment_method")["net_sales"].sum()

status_count = udaiveersingh["order_status"].value_counts()

city_orders = udaiveersingh.groupby("city")["order_id"].count()

monthly_sales = udaiveersingh.groupby("order_month")["net_sales"].sum()

product_quantity = udaiveersingh.groupby("product")[["net_sales","discount_amount"]].sum()

top_products = product_sales.nlargest(5)

category_orders = udaiveersingh.groupby("category")["order_id"].count()

total_sales = udaiveersingh["net_sales"].sum()

print(product_sales)
print(city_sales)
print(category_average)
print(payment_sales)
print(status_count)
print(city_orders)
print(monthly_sales)
print(product_quantity)
print(top_products)
print(category_orders)
print(total_sales)
print("Analysis Completed")



plt.figure(figsize=(10,5))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    color="green",
    marker="*",
    linewidth=2
)
plt.title("total_sales")
plt.xlabel("product")
plt.ylabel("sales")
plt.xticks(rotation=45)
plt.grid()
plt.show()


compare = udaiveersingh.groupby("quantity")["net_sales"].sum()

plt.figure(figsize=(10, 5))

plt.barh(
    compare.index,
    compare.values,
    color="blue"
)

plt.title("Quantity vs Net Sales", fontsize=16, fontweight="bold")
plt.xlabel("Quantity", fontsize=12)
plt.ylabel("Net Sales", fontsize=12)
plt.grid()
plt.tight_layout()
plt.show()

status_count = udaiveersingh["order_status"].value_counts()
plt.figure(figsize=(10,5))
plt.pie(
    status_count.values,
    labels=status_count.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.show()


plt.figure(figsize=(10,5))
plt.bar(
    top_products.index,
    top_products.values,
    color="green"
)
plt.title("Top_product")
plt.xlabel("Product")
plt.ylabel("Top")
plt.grid()
plt.show()



plt.figure(figsize=(10,5))
plt.fill_between(
    city_sales.index,
    city_sales["net_sales"],
    color="green",
    alpha=0.4
)
plt.plot(
    city_sales.index,
    city_sales["net_sales"],
    marker="o",
    linewidth=2
)
plt.title("City-wise Sales")
plt.xlabel("City")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 5))
plt.scatter(
    city_sales["quantity"],
    city_sales["net_sales"],
    s=120,
    alpha=0.7
)

plt.title("City-wise Quantity vs Net Sales")
plt.xlabel("Total Quantity")
plt.ylabel("Total Net Sales")
plt.grid()
plt.show()


plt.figure(figsize=(12, 6))
plt.plot(
    product_quantity.index,
    product_quantity["net_sales"],
    marker="o",
    markersize=7,
    linewidth=2.5,
    label="Net Sales"
)
plt.plot(
    product_quantity.index,
    product_quantity["discount_amount"],
    marker="s",
    markersize=6,
    linewidth=2,
    linestyle="--",
    label="Discount Amount"
)
plt.title("Product-wise Sales & Discount Analysis")
plt.xlabel("Product Name", fontsize=12)
plt.ylabel("Amount", fontsize=12)
plt.xticks(rotation=45)
plt.legend()
plt.grid(alpha=0.3, linestyle="--")
plt.tight_layout()
plt.show()




plt.figure(figsize=(12, 6))
plt.fill_between(
    product_quantity.index,
    product_quantity["net_sales"],
    alpha=0.4,
    label="Net Sales"
)
plt.plot(
    product_quantity.index,
    product_quantity["net_sales"],
    marker="o",
    linewidth=2,
    label="Sales Trend"
)
plt.title("Product-wise Net Sales Analysis")
plt.xlabel("Product Name")
plt.ylabel("Net Sales")
plt.xticks(rotation=45)
plt.legend()
plt.grid(alpha=0.3, linestyle="--")
plt.tight_layout()
plt.show()






fig, ax = plt.subplots(2, 3, figsize=(18, 10))

# 1. Monthly Sales - Line Chart
ax[0, 0].plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2,
    color="green"
)
ax[0, 0].set_title("Monthly Sales")
ax[0, 0].set_xlabel("Month")
ax[0, 0].set_ylabel("Net Sales")
ax[0, 0].tick_params(axis="x", rotation=45)
ax[0, 0].grid(alpha=0.3)


# 2. Top Products - Bar Chart
ax[0, 1].bar(
    top_products.index,
    top_products.values,
    color="blue"
)
ax[0, 1].set_title("Top 5 Products")
ax[0, 1].set_xlabel("Product")
ax[0, 1].set_ylabel("Sales")
ax[0, 1].tick_params(axis="x", rotation=45)
ax[0, 1].grid(axis="y", alpha=0.3)


# 3. Order Status - Pie Chart
ax[0, 2].pie(
    status_count.values,
    labels=status_count.index,
    autopct="%1.1f%%",
    startangle=90
)
ax[0, 2].set_title("Order Status Distribution")


# 4. City Sales - Bar Chart
ax[1, 0].bar(
    city_sales.index,
    city_sales["net_sales"],
    color="orange"
)
ax[1, 0].set_title("City-wise Sales")
ax[1, 0].set_xlabel("City")
ax[1, 0].set_ylabel("Net Sales")
ax[1, 0].tick_params(axis="x", rotation=45)
ax[1, 0].grid(axis="y", alpha=0.3)


# 5. Quantity vs Net Sales - Scatter
ax[1, 1].scatter(
    city_sales["quantity"],
    city_sales["net_sales"],
    s=100,
    color="purple",
    alpha=0.7
)
ax[1, 1].set_title("Quantity vs Net Sales")
ax[1, 1].set_xlabel("Quantity")
ax[1, 1].set_ylabel("Net Sales")
ax[1, 1].grid(alpha=0.3)


# 6. Product Sales - Area Chart
ax[1, 2].fill_between(
    range(len(product_sales)),
    product_sales.values,
    alpha=0.4,
    color="teal"
)
ax[1, 2].plot(
    range(len(product_sales)),
    product_sales.values,
    marker="o",
    color="teal"
)
ax[1, 2].set_title("Product-wise Sales")
ax[1, 2].set_xlabel("Products")
ax[1, 2].set_ylabel("Net Sales")
ax[1, 2].grid(alpha=0.3)

fig.suptitle(
    "Ecommerce Sales Analysis Dashboard",
    fontsize=20,
    fontweight="bold"
)
plt.tight_layout()
plt.savefig(
    "Ecommerce_Subplots_Dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


