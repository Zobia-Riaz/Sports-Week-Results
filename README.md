<div align="center">

# 🏆 Sports Week Results

![Python](https://img.shields.io/badge/Python-3.9%2B-257de0) ![Pandas](https://img.shields.io/badge/Pandas-data%20analysis-6a4ce2) ![HTML](https://img.shields.io/badge/HTML-report-f47230)

### 🌐 [Open the live HTML report](https://zobia-riaz.github.io/Sports-Week-Results/) · 📄 [PDF report](sports_week_report.pdf)

</div>

## 🎓 Student details

| | |
|---|---|
| **Name** | Zobia Riaz |
| **Roll No** | 24 |
| **Department** | Data Science |
| **Semester** | 5th |
| **University** | University of Malakand |
| **Instructor** | Mr Adnan Bacha |

![Report preview](report_preview.png)

A beginner-friendly Python and Pandas project that analyses the results of a university sports week.

## Questions answered

1. What are the department standings by total points?
2. Who is the top-scoring player?
3. How many events did each department play?

## Results for the included data (36 records)

| Rank | Department | Points | 1st places |
|---|---|---|---|
| 1 | Data Science | 130 | 10 |
| 2 | Mathematics | 50 | 2 |
| 3 | English | 44 | 1 |
| 4 | Computer Science | 38 | 1 |
| 5 | Information Technology | 32 | 1 |
| 6 | Cyber Security | 6 | 0 |

**Top scorer:** there is no single winner. 15 players are tied on 10 points, because each player
appears in only one event. All of them are listed in `top_scorers.csv`.

**Events per department:** Data Science played 7, Computer Science, English and Mathematics 5 each,
Information Technology 4 and Cyber Security 1.

## Features

- Python basics: variables, lists, dictionaries, `if`/`else`, loops and input validation
- Pandas: `read_csv()`, `head()`, `info()`, `describe()`, filtering, `sort_values()`, `groupby()` and `to_csv()`
- Cleaning: extra spaces, capital letters, data types, missing or invalid values and duplicates
- A calculated `performance_category` column (Winner, Runner-up, Third Place)
- A menu to look up any department's results
- An HTML report (`index.html`) with charts and tables

## Requirements

Python 3.9 or newer, Pandas 2.0 or newer and ReportLab 4.0 or newer.

## How to run

```bash
pip install -r requirements.txt
python sports_week_analysis.py
```

Type a department number to see its results, or `q` to quit.
To analyse another file with the same columns: `python sports_week_analysis.py my_file.csv`
(this overwrites the output files).

## Files

| File | Contents |
|---|---|
| `sports_week_results.csv` | Input data |
| `sports_week_analysis.py` | The program |
| `cleaned_sports_week_results.csv` | Cleaned data with performance category |
| `department_standings.csv` | Question 1 |
| `top_scorers.csv` | Question 2 |
| `events_per_department.csv` | Question 3 |
| `html_report.py` | Builds the web page |
| `index.html` | The HTML report |
| `pdf_report.py` | Builds the PDF |
| `sports_week_report.pdf` | The PDF report |

## Data rules

| Position | Points | Category |
|---|---|---|
| 1 | 10 | Winner |
| 2 | 8 | Runner-up |
| 3 | 6 | Third Place |

A missing position or points value is filled from the other one. Rows still incomplete are removed.
A duplicate means the same player, department and event.

The included data had no missing values or duplicates. The only fix needed was extra spaces
in the department names "Data Science " and "Cyber security ".
