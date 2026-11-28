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
