import pandas as pd
import matplotlib.pyplot as plt

messy = pd.DataFrame({
    "product": ["Widget A", "Widget B", "widget a", "Widget C", "Widget B",
                "Widget A", " Widget C", "Widget D", None, "Widget A"],
    "sales": ["150", "200", "175", "300", "200",
              "180", "250", "abc", "100", "-50"],
    "date": ["2025-01-01", "2025-01-01", "2025-01-02", "2025-01-02", "2025-01-03",
             "2025-01-03", "2025-01-04", "2025-01-04", "2025-01-05", "2025-01-05"],
    "region": ["North", "South", "north", "East", "South",
               "West", "east", "North", "South", "West"],
})

df = pd.DataFrame(messy)
print("=== Raw Data ===")
print(df)
print(f"\nShape: {df.shape}")
print(f"\nMissing values:\n{df.isnull().sum()}")


# Standardizes names and regions
def cleaner(row):
    row = row.str.strip().str.title()
    return row
df[["product", "region"]] = df[["product", "region"]].apply(cleaner)



# Converts sales to numeric and fixes them
df["sales"] = pd.to_numeric(df["sales"], errors="coerce")
df.loc[df["sales"] < 0, "sales"] = pd.NA


# Handles missing values
df = df.dropna(subset=["sales"])
df["product"] = df["product"].fillna("Unknown")

# Removes duplicates (in several rows)
df = df.drop_duplicates()


print("\n=== Clean Data ===")
print(df)
print(f"\nShape: {df.shape}")
print(f"\nMissing values:\n{df.isnull().sum()}")


fig , axes = plt.subplots(1, 3, figsize = (15, 5))

# Bar Chart: Sales by Product
sales_by_product = df.groupby("product")["sales"].sum()
axes[0].bar(sales_by_product.index, sales_by_product.values, color = "steelblue")
axes[0].set_title("Sales by Product")
axes[0].set_ylabel("Total Sales")
axes[0].tick_params(axis="x", rotation = 45)


# Line Chart: Daily Trend
daily_sales = df.groupby("date")["sales"].sum()
axes[1].plot(daily_sales.index, daily_sales.values, color="seagreen")
axes[1].set_title("Daily Sales")
axes[1].set_xlabel("Sales")

# Histogram: Distribution
df["sales"].dropna().hist(ax=axes[2], bins=6, color="coral", edgecolor="black")
axes[2].set_title("Sales Distribution")
axes[2].set_xlabel("Sales")
axes[2].set_ylabel("Frequency")


plt.tight_layout()
plt.savefig("employee_analysis.png", dpi=150)
plt.show()
