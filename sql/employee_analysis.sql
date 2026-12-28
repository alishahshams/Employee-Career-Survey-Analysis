-- Employee Career Survey Analysis

CREATE DATABASE IF NOT EXISTS employee_career_analysis;

USE employee_career_analysis;

USE employee_career_analysis;

-- 1. Overall KPIs Summary
SELECT
    COUNT(*) AS total_employees,
    ROUND(AVG(satisfaction_level), 3) AS avg_job_satisfaction,
    ROUND(AVG(last_evaluation), 3) AS avg_evaluation_score,
    ROUND(AVG(number_project), 2) AS avg_projects,
    ROUND(AVG(average_montly_hours), 1) AS avg_monthly_hours,
    ROUND(AVG(time_spend_company), 2) AS avg_tenure_years,
    ROUND(AVG(promotion_last_5years) * 100, 2) AS promotion_rate_pct,
    ROUND(AVG(Work_accident) * 100, 2) AS work_accident_rate_pct
FROM cleaned_employee_survey;


-- 2. Department-wise Analysis
SELECT
    dept,
    COUNT(*) AS employee_count,
    ROUND(AVG(satisfaction_level), 3) AS avg_satisfaction,
    ROUND(AVG(last_evaluation), 3) AS avg_evaluation,
    ROUND(AVG(average_montly_hours), 1) AS avg_monthly_hours,
    SUM(promotion_last_5years) AS total_promotions,
    ROUND(AVG(promotion_last_5years) * 100, 2) AS promotion_rate_pct
FROM cleaned_employee_survey
GROUP BY dept
ORDER BY avg_satisfaction DESC;


-- 3. Salary Level Distribution & Satisfaction
SELECT
    salary,
    COUNT(*) AS employee_count,
    ROUND(AVG(satisfaction_level), 3) AS avg_satisfaction,
    ROUND(AVG(average_montly_hours), 1) AS avg_monthly_hours,
    ROUND(AVG(promotion_last_5years) * 100, 2) AS promotion_rate_pct
FROM cleaned_employee_survey
GROUP BY salary
ORDER BY FIELD(salary, 'low', 'medium', 'high');


-- 4. Career Tenure & Promotions
SELECT
    time_spend_company AS years_at_company,
    COUNT(*) AS employee_count,
    ROUND(AVG(satisfaction_level), 3) AS avg_satisfaction,
    ROUND(AVG(number_project), 2) AS avg_projects,
    ROUND(AVG(promotion_last_5years) * 100, 2) AS promotion_rate_pct
FROM cleaned_employee_survey
GROUP BY time_spend_company
ORDER BY time_spend_company;


-- 5. Workload vs Satisfaction
SELECT
    number_project,
    COUNT(*) AS employee_count,
    ROUND(AVG(satisfaction_level), 3) AS avg_satisfaction,
    ROUND(AVG(last_evaluation), 3) AS avg_evaluation,
    ROUND(AVG(average_montly_hours), 1) AS avg_monthly_hours
FROM cleaned_employee_survey
GROUP BY number_project
ORDER BY number_project;


-- 6. High Workload + Low Satisfaction Employees
SELECT
    `Emp ID`,
    dept,
    salary,
    number_project,
    average_montly_hours,
    satisfaction_level,
    time_spend_company
FROM cleaned_employee_survey
WHERE average_montly_hours >= 240
  AND satisfaction_level < 0.40
ORDER BY average_montly_hours DESC
LIMIT 20;


-- 7. High Performing Employees Without Promotion
SELECT
    `Emp ID`,
    dept,
    salary,
    last_evaluation,
    satisfaction_level,
    time_spend_company
FROM cleaned_employee_survey
WHERE last_evaluation >= 0.85
  AND time_spend_company >= 3
  AND promotion_last_5years = 0
ORDER BY last_evaluation DESC
LIMIT 20;
