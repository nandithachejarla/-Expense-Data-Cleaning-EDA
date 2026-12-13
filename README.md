# Expense Data Cleaning and Exploratory Data Analysis

## 1. Project Overview

This project focuses on cleaning and analyzing a fictional personal expense dataset using Python.

The project uses Pandas, NumPy, and Matplotlib to clean data, calculate expense statistics, and visualize category-wise expenditure.

## 2. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib

## 3. Project Files

- `expenses.csv` – Original expense dataset.
- `clean.csv` – Cleaned dataset.
- `analysis.py` – Main Python program for data cleaning, analysis, and visualization.
- `category_expenses.png` – Category-wise expense bar chart.
- `tests/test_analysis.py` – Automated test cases.
- `README.md` – Project documentation.

## 4. Data Cleaning

The following operations were performed:

- Identified missing values.
- Identified and removed duplicate records.
- Standardized category names.
- Converted the Date column into datetime format.
- Replaced missing Amount values with the median.
- Ensured the Amount column contains numeric values.

## 5. Exploratory Data Analysis

The analysis includes:

- Category-wise expense totals.
- Total expenditure.
- Average expenditure.
- Median expenditure.
- Highest expense category.

### Results

- Total expenditure: 3540
- Average expenditure: 196.67
- Highest expense category: Education

### Category-wise Expenses

| Category | Amount |
|---|---:|
| Education | 1350 |
| Entertainment | 550 |
| Food | 700 |
| Shopping | 650 |
| Travel | 290 |

## 6. Data Visualization

A bar chart was created using Matplotlib to display category-wise expenses.

The chart includes a title, axis labels, and values above each bar.

## 7. Testing

Four automated test cases were executed:

1. Normal expense data.
2. Single expense record.
3. Missing Amount values.
4. Empty dataset.

All four test cases passed successfully.

## 8. How to Run the Project

### Step 1: Install dependencies

```bash
pip install pandas numpy matplotlib
```

### Step 2: Run the program

```bash
python analysis.py
```

### Step 3: Run automated tests

```bash
python -m unittest discover -s tests -v
```

## 9. Observations

- Education has the highest recorded expenditure.
- Travel has the lowest recorded expenditure.
- Missing Amount values were handled using median imputation.
- Duplicate records were successfully removed.

## 10. Limitations

- The dataset contains fictional expense records.
- Missing amounts are estimated using the median, so they may not represent actual expenses.
- The dataset contains only a limited number of records.
- The analysis does not include currency conversion or real-time expense tracking.

## 11. Conclusion

The project demonstrates basic data cleaning, exploratory data analysis, statistical calculations, data visualization, and automated testing using Python libraries.