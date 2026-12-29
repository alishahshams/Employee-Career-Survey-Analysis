# Employee Career Survey Analysis

An end-to-end data analytics project analyzing job satisfaction, performance evaluations, working hours, and promotion patterns across **14,999 employees** using **Python, MySQL, Power BI, and Streamlit**.

## Live Demo
- [Dashboard (Streamlit)](https://employee-career-survey-analysis-ftxkscd4qtkskjfmniihaq.streamlit.app/)
- [GitHub Repository](https://github.com/alishahshams/Employee-Career-Survey-Analysis)

## Key Metrics
| Metric | Value |
| --- | --- |
| Total Employees | 14,999 |
| Avg Satisfaction Score | 0.61 / 1.00 |
| Avg Last Evaluation | 0.72 / 1.00 |
| Promotion Rate (Last 5 Years) | 2.13% |
| Avg Monthly Working Hours | 201.05 (Median: 200.0, Min: 96, Max: 310) |

## Key Insights (SQL Query #7: Unpromoted Top Performers)
Filtered employees with `last_evaluation >= 0.85`, `time_spend_company >= 3`, and `promotion_last_5years = 0` (`LIMIT 20`):
- **All 20** employees in the sample achieved a perfect `1.0` evaluation score.
- **Salary breakdown:** 10 medium (50%), 9 low (45%), and only 1 high (5% — `Emp ID 13351`, `technical`).
- **Department breakdown:** `sales` (7), `technical` (5), `support` (3), `randd` (2), `management` (1), `product_mng` (1), `hr` (1).
- **Retention risk highlight:** `Emp ID 8678` (`support`, `low` salary, 4 years tenure) holds a `1.0` evaluation with satisfaction down to `0.20`.

## Tech Stack
- **Python (Pandas, Matplotlib):** Data cleaning & exploratory data analysis (`notebooks/`)
- **MySQL:** Database schema & 7 analytical SQL queries (`sql/employee_analysis.sql`)
- **Power BI:** DAX KPI measures & executive dashboard (`dashboard/employee_dashboard.pbix`)
- **Streamlit & Plotly:** Live interactive web dashboard (`dashboard/dashboard/app.py`)

## Project Structure
```text
Employee_Career_Survey_Analysis/
├── data/processed/cleaned_employee_survey.csv
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_cleaning.ipynb
│   └── 03_exploratory_data_analysis.ipynb
├── sql/employee_analysis.sql
├── dashboard/
│   ├── employee_dashboard.pbix
│   └── dashboard/app.py
├── screenshots/
├── requirements.txt
└── README.md
