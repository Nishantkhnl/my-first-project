# Cleaning Excel Data with Python (Beginner Friendly)

A tiny, well-commented project that shows how to clean messy data from an Excel
file using Python and [pandas](https://pandas.pydata.org/). Great as a first
data-cleaning exercise.

## What's inside

| File | What it does |
|------|--------------|
| `create_sample_data.py` | Creates `messy_data.xlsx` — a realistic messy spreadsheet to practice on |
| `clean_excel_data.py` | Reads the messy file, cleans it step by step, and saves `cleaned_data.xlsx` |
| `requirements.txt` | The two libraries you need |

## Setup

You need Python 3. Then install the libraries:

```bash
pip install -r requirements.txt
```

- **pandas** does the data cleaning.
- **openpyxl** lets pandas read and write `.xlsx` files.

## Run it

```bash
python create_sample_data.py   # step 1: make the messy file
python clean_excel_data.py     # step 2: clean it
```

You'll see the data printed **before** and **after** cleaning, and a new file
`cleaned_data.xlsx` will appear.

## What the cleaning does

The script fixes the most common spreadsheet problems, one step at a time:

1. **Removes fully empty rows.**
2. **Trims spaces and fixes capitalisation** in text columns (`"  london "` → `"London"`).
3. **Turns text like `"$1,200"` into a real number** (`1200`) so you can do maths on it.
4. **Converts the Age column to numbers.**
5. **Fills in missing values** — blank ages/salaries get the column average; rows with no name are dropped.
6. **Removes duplicate rows.**
7. **Renumbers the rows** so the result looks clean.

Each step is explained with comments inside `clean_excel_data.py`.

## Using it on your own file

1. Put your Excel file next to the scripts.
2. Open `clean_excel_data.py` and change the top line:
   ```python
   INPUT_FILE = "your_file.xlsx"
   ```
3. Adjust the column names in the cleaning steps (e.g. `"Name"`, `"City"`,
   `"Salary"`) to match your own columns.
4. Run `python clean_excel_data.py`.

> Tip: Not every step applies to every file. Comment out the steps you don't
> need — that's the best way to learn what each one does.
