# Customer Data Cleaning with pandas

A small, re-runnable script that takes a messy `customers.csv` file, fixes common data-quality problems, adds a few derived columns, and saves a tidy copy.

This is a practice project for learning pandas as part of a data engineering path. It uses made-up data only.

## What it fixes

| Problem in the raw file | How the script handles it |
|---|---|
| Extra spaces (`"  Asha "`) | Strips leading and trailing spaces |
| Inconsistent capitalisation (`RAVI`, `surat`) | Converts names and cities to Title Case |
| Blank text values | Turns them into missing values |
| Duplicate rows | Removes exact duplicates (after text cleaning, so near-duplicates are caught) |
| Missing names | Fills them with `Unknown` |
| Invalid ages (`abc`) | Converts to numbers; invalid values become `NaN` |
| Mixed date formats (`2024-01-05`, `05/03/2024`) | Parses each value with `format="mixed"`; unparseable values become `NaT` |

## Columns added

| Column | Meaning |
|---|---|
| `joined_year` | Year from the `joined` date |
| `joined_month` | Month number from the `joined` date |
| `is_adult` | `True` if age is 18 or more, `False` if under 18, missing if age is unknown |

## Requirements

- Python 3.8 or newer
- pandas 2.0 or newer (needed for `format="mixed"` date parsing)

```bash
pip install pandas
```

## How to run

Place `customers.csv` in the same folder, then:

```bash
python clean_customers.py
```

The file names are set at the top of the script (`INPUT_FILE` and `OUTPUT_FILE`). Change them there if your files are named differently.

The script prints the cleaned data, missing-value counts, and basic age statistics, then writes `customers_clean.csv`.

## Example

Raw input (`customers.csv`):

```
id,name,city,age,joined
1,  Asha ,Surat,25,2024-01-05
2,RAVI,surat,,2024-02-10
3,Meena,Mumbai,31,05/03/2024
3,Meena,Mumbai,31,05/03/2024
4,Kiran,Pune,abc,2024-04-01
5,,Delhi,29,2024-05-15
6,Neha,  SURAT ,17,2024-06-20
```

Cleaned output (`customers_clean.csv`):

```
id,name,city,age,joined,joined_year,joined_month,is_adult
1,Asha,Surat,25.0,2024-01-05,2024,1,True
2,Ravi,Surat,,2024-02-10,2024,2,
3,Meena,Mumbai,31.0,2024-05-03,2024,5,True
4,Kiran,Pune,,2024-04-01,2024,4,
5,Unknown,Delhi,29.0,2024-05-15,2024,5,True
6,Neha,Surat,17.0,2024-06-20,2024,6,False
```

Result: 7 rows in, 6 rows out (1 duplicate removed), 2 ages left missing.

## How the script works

The script is a single file that runs from top to bottom, one numbered step at a time, with comments explaining each step.

1. Load `customers.csv` with `pd.read_csv`
2. Clean the `name` and `city` text with `str.strip()` and `str.title()`
3. Convert `age` to numbers with `pd.to_numeric(errors="coerce")`
4. Convert `joined` to dates with `pd.to_datetime(format="mixed", errors="coerce")`
5. Remove duplicate rows with `drop_duplicates()`
6. Fill missing names with `fillna("Unknown")`
7. Add `joined_year`, `joined_month`, and `is_adult`
8. Print the cleaned data, missing-value counts, and age summary
9. Save the result with `to_csv`

## Decisions and limitations

- **Ages are not guessed.** Missing and invalid ages stay missing instead of being filled with 0 or an average, because a made-up age could be mistaken for real data. `is_adult` stays missing for these rows.
- **Dates like `05/03/2024` are read month-first**, so the example becomes 3 May 2024, not 5 March. If your data is day-first, the date handling needs to change, and you should confirm the format with whoever supplies the file.
- **Only exact duplicate rows are removed.** Two rows with the same `id` but different details would both be kept.
- **Placeholder names** (`Unknown`) are a choice. Dropping those rows may suit other uses.
- The sample data is synthetic. Do not commit real customer data to a public repository.

## Project structure

```
.
├── clean_customers.py   # the cleaning script
├── customers.csv        # sample messy input (synthetic)
└── README.md
```

## Possible next steps

- Move each step into a function, then add `pytest` tests for them.
- Load the cleaned data into PostgreSQL with SQLAlchemy.
- Add data-quality checks (for example, with Great Expectations) and log rejected rows.
- Schedule the script with cron or Airflow.