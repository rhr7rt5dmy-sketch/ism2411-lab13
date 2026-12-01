# Reflection Questions
#
# 1. A Boolean filter selects rows that meet a specific condition.
# For example, df[df['region'] == 'South'] selects only orders
# from the South region.
#
# 2. df['revenue'] returns a Series (one-dimensional).
# df[['revenue']] returns a DataFrame (two-dimensional).
# This matters when selecting columns because some pandas
# operations require a DataFrame instead of a Series.
#
# 3. Pandas is better than Excel for this task because it can
# quickly process thousands of rows, filter data, calculate
# new columns, and repeat the same analysis with code.


# Import pandas
import pandas as pd

# Load the retail sales CSV
df = pd.read_csv("data/retail_sales.csv")

# Display the first five rows
print(df.head())

# Display the number of rows and columns
print(df.shape)

# Display the column names
print(df.columns.tolist())

# Display the data types
print(df.dtypes)

# Exercise 2: Filter for South region orders
south = df[df['region'] == 'South']

# Print the number of South region orders
print(len(south))

# Display the first five South region orders
print(south.head())

# Exercise 3: Sort orders by revenue (highest to lowest)
top_orders = df.sort_values('revenue', ascending=False).head(5)

# Display the five highest-revenue orders
print(top_orders)

# Exercise 4: Filter South region orders with revenue over $1,000
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

# Print the number of matching orders
print(len(big_south))

# Display the first five matching orders
print(big_south.head())

# Exercise 5: Calculate revenue per unit
df['per_unit'] = df['revenue'] / df['quantity']

# Display the first five rows with the new column
print(df.head())

# Calculate and print the average revenue per unit
print(df['per_unit'].mean())

# Exercise 6: Explore the regions
print(df['region'].unique())

# Count orders in each region
print(df['region'].value_counts())

# Exercise 7: Select specific columns
small_df = df[['region', 'product', 'revenue']]

# Display the shape of the new DataFrame
print(small_df.shape)

# Display the first five rows
print(small_df.head())

# Exercise 8: Export the explored DataFrame
df.to_csv('data/explored.csv', index=False)

# Confirm that the file was created
import os
print(os.path.exists('data/explored.csv'))