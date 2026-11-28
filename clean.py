# Self-Assessment Questions 
# Question 1 - The fill decision feels the most ambiguous to me. I filled quantity_sold
#    (94 missing, about 2%) with the mean, but I don't know why those values
#    are missing. If they're missing because of returns or system errors, the
#    mean could be a bad guess. I'd want to ask whoever collected the data
#    what a blank quantity means. I also filled before I removed the 9,999
#    placeholders, so the mean was probably a little inflated.
# Question 2 - Mostly yes. My Exercise 3 and 6 comments explain why (IDs can't be
#    guessed, 9,999 is a placeholder, negatives are returns). My Exercise 4
#    code had no comments, so I'd add short ones saying why I used
#    errors="coerce" (so bad dates become NaT instead of crashing) and why I
#    stripped "$" and "," (so the text can be converted to a number).
# Question 3 - The biggest surprise was the revenue max of 59,994, which is exactly
#    9,999 x $6. The placeholder quantity was hiding in the data and .info()
#    never showed it. After I dropped those 3 rows, the revenue mean fell
#    from 440.97 to 409.32, so a few fake rows changed the average a lot.


"--- Exercise 1 ---"

import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# Data Quality Issues:
# 1. Customer ID has 7.54% missing (362 of 4,800 rows), the highest of any column.
# 2. Unit Price is dtype str (object) but should be float, since it's a numeric price. It has 0 nulls, so the problem is the type, not missing data.
# 3. Region has 2.31% missing (111 of 4,800 rows).

"--- Exercise 2 ---"

df.columns = df.columns.str.lower().str.replace(" ", "_"); print(df.columns.tolist())

"--- Exercise 3 ---"
print("Shape before:", df.shape)

# Choice 1: DROP rows missing order_id or order_date.
# order_id (31 missing) is the unique identifier for each sale, so a row
# without one can't be traced or checked for duplicates. order_date
# (25 missing) is needed for any time-based analysis. Guessing either
# value would invent data, so removing those rows is safer.
df = df.dropna(subset=["order_id", "order_date"])

# Choice 2: FILL quantity_sold with the column mean.
# Only 94 of 4,800 values are missing (1.96%), so filling them with the
# mean keeps those rows while barely shifting the column's average.
# I fill after dropping, so the mean comes from the rows I'm keeping.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print("Shape after:", df.shape)
print(df[["order_id", "order_date", "quantity_sold"]].isnull().sum())

"--- Exercise 4 ---"

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates that became NaT:", df["order_date"].isna().sum())

df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes) 

"--- Exercise 5 ---"

print("Duplicate rows:", df.duplicated().sum())
print("Shape before:", df.shape)

df = df.drop_duplicates()

print("Shape after:", df.shape)

"--- Exercise 6 ---"

print(df.describe())

# SUSPICIOUS STATISTICS
# 1. Revenue max of 59,994 is about 138 times the 75th percentile (433.40)
#    and equals exactly 9,999 x $6.00. A $6 item can't produce a $60K order,
#    so this is the 9,999 quantity placeholder multiplying a normal price,
#    not a real sale. Removing those 3 rows cut the revenue mean from 440.97
#    to 409.32 and the std from 1,520.74 to 838.33.
# 2. Revenue mean (409.32 after cleanup) is about 2.8 times the median
#    (144.99), so the data is right-skewed. Most orders are low-ticket, with
#    the middle 50% between $50 and $432, while a few bulk or high-priced
#    orders pull the mean up. For the business, the median describes a
#    typical order better than the mean. 

# DROPPED ROWS
# quantity_sold of 9,999 is a placeholder someone typed, not a real order,
# so those rows are removed. Negative revenues are kept because they are
# returns, real money that went back to customers.
df = df[df["quantity_sold"] != 9999]
print("Shape after dropping placeholders:", df.shape)
print(df.describe())

"--- Exercise 7 ---"

df.to_csv("data/clean_sales.csv", index=False)

# Reload without parse_dates: order_date comes back as text
check = pd.read_csv("data/clean_sales.csv")
check.info()

# Reload with parse_dates: order_date is datetime64
clean = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
clean.info()