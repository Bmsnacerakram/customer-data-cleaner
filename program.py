import os
from openpyxl.utils import get_column_letter
import pandas as pd

df = pd.read_csv("fake_customer_data_with_errors.csv")

df.columns = df.columns.str.strip().str.title()
df = df.loc[:, ~df.columns.duplicated(keep="first")]
df["Customerid"] = (
    df["Customerid"].str.lower().str.strip().str.replace(" ", "_")
)
df["Name"] = df["Name"].str.lower().str.strip()
df["Gender"] = df["Gender"].str.lower().str.strip().str.replace(" ", "_")
df["Productcategory"] = (
    df["Productcategory"].str.lower().str.strip().str.replace(" ", "_")
)

print(df.columns)
print(f"nombre espace : {df.isna().sum()}")
print(f"nombre dumplicat : {df.duplicated().sum()}")

df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
df = df.drop_duplicates()
print(df)
print(f"nombre dumplicat : {df.duplicated().sum()}")

df = df.drop(columns="Unnamed", errors="ignore")

df["Gender"] = df["Gender"].replace({"m": "male", "f": "female"})

df = df[df["Age"].isna() | ((df["Age"] > 1) & (df["Age"] < 100))]
df = df[df["Rating"].isna() | ((df["Rating"] >= 1) & (df["Rating"] <= 10))]

df["Purchasedate"] = pd.to_datetime(df["Purchasedate"], errors="coerce")

pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)
pd.set_option("display.width", 1000)

os.makedirs("data", exist_ok=True)


xlsx_path = os.path.join("data", "new_table.xlsx")
with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
  df.to_excel(writer, index=False, sheet_name="Customers")
  sheet = writer.sheets["Customers"]

  for idx, col in enumerate(sheet.columns, start=1):
    col_letter = get_column_letter(idx)
    longest = max(
        (len(str(cell.value)) if cell.value is not None else 0 for cell in col),
        default=0,
    )
    sheet.column_dimensions[col_letter].width = longest + 4

print("table : ")
print(df)