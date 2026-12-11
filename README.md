# Future Workforce Intelligence
### HR Analytics, Machine Learning & Future Skills Intelligence
## 🚀 Live Demo### [📊 Employee Attrition Risk Prediction](https://youssef-mohamed-prog.github.io/ttrition-project/)Helps HR teams identify employees at risk of leaving before it happens. It analyzes employee data using three Machine Learning models (Logistic Regression, Random Forest, and XGBoost) and shows the level of attrition risk, so managers can take action early.### [🤖 Solo Leveling – AI Assistant](https://hr-assistant-vw2d.onrender.com/)Supports career growth and self-development. Ask it about jobs, labor market needs, and required skills to decide what to learn next and prepare for the job you want.
## 1. Project Overview
Future Workforce Intelligence is a data analytics project designed to help organizations understand their current workforce, analyze employee attrition, identify skill gaps, and explore future workforce trends.

The project combines HR Analytics, Machine Learning, and Job & Skills Intelligence to transform data into meaningful insights that support better workforce planning and management decisions.

It provides an integrated view of current employees, employee attrition patterns, occupational skills, emerging technologies, and future workforce requirements.

The project also includes Solo Leveling, an AI assistant that helps users explore jobs, labor market needs, required skills, and self-development.

## 2. Project Objectives

- Analyze workforce demographics and employee distribution.
- Understand employee attrition patterns and contributing factors.
- Use Machine Learning to estimate employee attrition risk.
- Explore job roles, occupational skills, and required technologies.
- Identify skill gaps between current workforce requirements and future job trends.
- Support workforce planning and training decisions through data-driven insights.
- Provide an AI assistant that guides users in career exploration and self-development.

## 3. Data Sources

The project uses three main data sources:

### IBM HR Analytics Employee Attrition Dataset

Used to analyze employee information, workforce distribution, job satisfaction, and attrition patterns.

- 1,470 employee records.
- 35 original columns.

### O*NET Database

Used to explore occupations, skills, tasks, work activities, and technology skills associated with different job roles.

### World Economic Forum (WEF) – Future of Jobs Report 2025

Used to understand future job trends, emerging skills, declining skills, and technological changes affecting the labor market.

> Note: The IBM HR dataset is synthetic and does not represent actual employee records from a real organization.

## 4. Data Preparation & Processing

Data preparation was performed using Python and Power Query.

The main steps included:

- Inspecting and understanding the datasets.
- Handling missing values and duplicate records.
- Removing unnecessary columns.
- Cleaning and standardizing column names and data formats.
- Transforming categorical variables.
- Creating useful calculated features and employee groups.
- Preparing O*NET and WEF datasets for analysis.
- Building relationships and mapping tables to connect different data sources.
- Preparing the final datasets for Power BI and Machine Learning.

## 5. Tools & Technologies

- Power BI: Interactive dashboards and data visualization.
- Python: Data cleaning, processing, and analysis.
- Pandas: Data manipulation and preparation.
- Scikit-learn: Machine Learning model development.
- XGBoost: Gradient boosting model.
- SQL: Data querying and management.
- DAX: Measures and calculated metrics.
- FastAPI: API development and integration.
- GitHub: Version control and project management.

## 6. Dashboard Structure

The Power BI dashboard consists of six main analytical pages.

### Page 1 – Workforce Overview
- Total Employees.
- Average Age.
- Average Monthly Income.
- Average Years at Company.
- Employee distribution by department, job role, gender, age group, and job level.

### Page 2 – Attrition Analysis

Analyzes employee attrition patterns and explores factors associated with employees leaving the organization.

Key insights:

- Employees who left.
- Attrition Rate.
- Average Job Satisfaction among employees who left.
- Overtime analysis.
- Attrition distribution by department and job role.
- Comparison between overtime and non-overtime employees.

### Page 3 – ML Attrition Risk

Uses Machine Learning models to estimate employee attrition risk.

The analytical process includes:

- Selecting an employee.
- Automatically loading employee information.
- Analyzing employee characteristics.
- Applying three Machine Learning models.
- Estimating attrition risk.
- Displaying risk levels.
- Supporting management decisions through predictive insights.

### Page 4 – Job & Skills Intelligence

Uses O*NET data to explore occupations and understand the skills, tasks, and technologies associated with different job roles.

Key insights:

- Occupational information.
- Required skills.
- Work activities and tasks.
- Technology skills.
- Job role mapping between IBM HR Analytics and O*NET occupations.

### Page 5 – Future Skills & Technology Trends

Uses World Economic Forum (WEF) data to explore how jobs and skills are expected to change in the future.

Key insights:

- Rising skills.
- Declining skills.
- Core skills.
- Emerging technology trends.
- Future workforce requirements.

### Page 6 – Future Workforce Intelligence

Combines insights from O*NET and WEF to identify skill gaps and understand future workforce requirements.

Key insights:

- Skills gap analysis by job role.
- Average skill gap score.
- High-gap job roles.
- Rising and declining skills.
- Role and skill comparison.
- Identification of potential training needs.

## 7. Machine Learning Models

Three Machine Learning models were developed for employee attrition prediction:

### Logistic Regression

A classification model used to estimate the probability of employee attrition based on employee characteristics.

### Random Forest

An ensemble learning model that combines multiple decision trees to capture complex relationships and improve prediction performance.

### XGBoost

A gradient boosting algorithm that builds sequential decision trees to improve predictive performance.

The models are used to estimate employee attrition risk and support workforce management decisions.

🔗 Try the models: [Employee Attrition Risk Prediction](https://youssef-mohamed-prog.github.io/ttrition-project/)

## 8. Solo Leveling – AI Assistant

Solo Leveling is an AI chat assistant designed to support career exploration and self-development through simple conversations, with an Arabic interface.

### Goal

To help users understand what the labor market needs and how to develop the skills required for the jobs they want.

### What You Can Do

- Ask about different jobs and career paths.
- Explore labor market needs.
- Discover the skills required for a specific job.
- Get guidance on learning and self-development.
- Ask questions about programming and everyday topics.

🔗 Try the assistant: [Solo Leveling](https://hr-assistant-vw2d.onrender.com/)

## 9. Project Results & Key Insights

The project provides an integrated analytical environment that helps users:

- Understand workforce structure and employee distribution.
- Identify attrition patterns and potential risk factors.
- Estimate employee attrition risk using Machine Learning.
- Explore occupational skills and technology requirements.
- Understand future labor market trends.
- Identify skill gaps and potential workforce training needs.
- Support data-driven workforce planning and management decisions.
- Get career and self-development guidance through the Solo Leveling assistant.

Turning Workforce Data into Future-Ready Decisions.

Provides an overview of the current workforce through key performance indicators and interactive visualizations.

Key insights:
