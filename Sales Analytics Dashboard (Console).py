
import numpy as np

# --------------------------------
# 1. CREATE SALES DATASET
# --------------------------------

product_id = np.array([
    "P101", "P102", "P103", "P104", "P105",
    "P106", "P107", "P108", "P109", "P110"
])

monthly_sales = np.array([
    120, 85, 150, 60, 200,
    95, 175, 45, 130, 110
])

revenue = np.array([
    24000, 17000, 45000, 12000, 60000,
    28500, 52500, 9000, 39000, 33000
])

profit = np.array([
    6000, 3400, 13500, 2400, 18000,
    5700, 15750, 1350, 11700, 9900
])

# --------------------------------
# 2. SALES ANALYSIS
# --------------------------------

total_revenue = np.sum(revenue)

average_revenue = np.mean(revenue)

highest_sales = np.max(monthly_sales)

lowest_sales = np.min(monthly_sales)

total_profit = np.sum(profit)

profit_percentage = (total_profit / total_revenue) * 100

# Best and Worst Selling Products
best_index = np.argmax(monthly_sales)

worst_index = np.argmin(monthly_sales)

best_product = product_id[best_index]

worst_product = product_id[worst_index]

# --------------------------------
# 3. TOP 5 PRODUCTS BY REVENUE
# --------------------------------

top_5_indices = np.argsort(revenue)[::-1][:5]

# --------------------------------
# 4. DISPLAY SALES DASHBOARD
# --------------------------------

print("\n======================================")
print("       SALES ANALYTICS DASHBOARD")
print("======================================")

print("\n-------- GENERAL SALES REPORT --------")

print("\nTotal Revenue       :", total_revenue)
print("Average Revenue     :", average_revenue)
print("Total Profit        :", total_profit)
print("Profit Percentage   :", round(profit_percentage, 2), "%")

print("\n--------- SALES PERFORMANCE ----------")

print("\nHighest Sales       :", highest_sales)
print("Lowest Sales        :", lowest_sales)

print("\nBest Selling Product:", best_product)
print("Worst Selling Product:", worst_product)

print("\n***** TOP 5 PRODUCTS BY REVENUE *****")

print(f"\n{'Product ID':<15} {'Revenue':>12}")
print("-" * 39)

for i in top_5_indices:
    print(f"{product_id[i]:<15} {revenue[i]:>12,}")

print("-" * 39)

print("\n=======================================")
print("          END OF REPORT")
print("=======================================")
