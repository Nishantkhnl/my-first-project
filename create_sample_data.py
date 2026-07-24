"""
create_sample_data.py
----------------------
Creates a messy Excel file (messy_data.xlsx) so you have something realistic
to practice cleaning on. Run this ONCE, then run clean_excel_data.py.

The data below is intentionally "dirty". It has the kinds of problems you meet
in real spreadsheets:
  - Extra spaces around text          ("  Alice ")
  - Inconsistent capitalisation       ("BOB", "bob", "Bob")
  - Duplicate rows                     (the same person twice)
  - Missing / blank cells              (an empty age)
  - Mixed formats in a column          (prices written as "$1,200" and "900")
  - A completely empty row
"""

import pandas as pd

# Each key becomes a column; each list is that column's values (top to bottom).
messy = {
    "Name":   ["  Alice ", "BOB", "Charlie", "bob", "Charlie", None, "  Dana"],
    "Age":    ["25", "30", None, "30", None, None, "40"],
    "City":   ["New York", "london", "New York ", "London", "New York ", None, "Paris"],
    "Salary": ["$1,200", "900", "$3,000", "900", "$3,000", None, "2,500"],
}

df = pd.DataFrame(messy)

# index=False stops pandas from writing an extra unnamed row-number column.
df.to_excel("messy_data.xlsx", index=False)

print("Created messy_data.xlsx")
print(df)
