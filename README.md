# Task 1 - Data Cleaning & Preprocessing

## Internship Project

This project demonstrates data cleaning and preprocessing using Python and Pandas.

## Objectives

- Import a dataset using Python.
- Inspect the dataset structure.
- Identify missing values.
- Identify duplicate records.
- Identify inconsistent data entries.
- Handle missing values.
- Remove duplicate records.
- Correct data types.
- Handle invalid values.
- Prepare the dataset for further analysis.
- Save the cleaned dataset as a new CSV file.

## Technologies Used

- Python
- Pandas
- NumPy

## Project Structure

```text
Task-1-Data-Cleaning/
│
├── data/
│   ├── raw_dataset.csv
│   └── cleaned_dataset.csv
│
├── data_cleaning.py
├── requirements.txt
└── README.md
```

## Dataset

The raw dataset contains employee information:

- Employee_ID
- Name
- Email
- Age
- Gender
- City
- Salary
- Join_Date

The raw dataset intentionally contains common data-quality problems so the cleaning process can be demonstrated.

## Data Problems Identified

The dataset contains:

1. Missing values
2. Duplicate records
3. Inconsistent gender values such as `Male`, `male`, `M`, `Female`, and `F`
4. Extra whitespace
5. Inconsistent city formatting
6. Numeric values stored as text
7. An invalid age value
8. A negative salary value
9. Missing email information

## Cleaning Performed

### Missing Values

- Numeric missing values were filled using the median.
- Categorical missing values were filled using the mode.
- Missing email was replaced with `not_provided@example.com` rather than inventing an email address.

### Duplicate Records

Duplicate rows were detected and removed using Pandas `drop_duplicates()`.

### Inconsistent Values

Gender values were standardized to:

- Male
- Female

City names were standardized using title case and whitespace trimming.

### Data Types

The following data types were corrected:

- Employee_ID → integer
- Age → numeric
- Salary → numeric
- Join_Date → datetime

### Invalid Values

- Unrealistic ages were treated as missing and filled with the median.
- Negative salary values were treated as invalid and filled with the median.

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python data_cleaning.py
```

The cleaned dataset will be saved as:

```text
data/cleaned_dataset.csv
```

## Result

The final dataset contains cleaned, standardized, duplicate-free data that is ready for further analysis.

## Author

Internship Task 1 - Data Cleaning & Preprocessing
