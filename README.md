# Healthcare Member Adherence & Utilization Analytics

## Project Overview
This is a real-world style healthcare data analytics portfolio project focused on medication adherence, chronic condition management, claims utilization, and outreach effectiveness.

The project uses fully synthetic data and is designed to demonstrate skills in:
- SQL data modeling and KPI development
- Python data generation and exploratory analysis
- Healthcare analytics concepts such as PDC, member risk, claims utilization, and outreach performance
- Power BI dashboard design
- GitHub-ready project documentation

## Business Problem
Healthcare organizations need to identify members who are at risk of poor medication adherence and higher avoidable utilization. Poor adherence can lead to increased emergency room visits, inpatient admissions, and higher total cost of care.

This project answers:
- What percentage of members are adherent to chronic medications?
- Which conditions and plan types have the lowest adherence?
- Do non-adherent members show higher ER/inpatient utilization?
- Which outreach channels are most effective?
- Which member segments should be prioritized for care-management outreach?

## Tools Used
- Python: pandas, numpy
- SQL: table creation and KPI queries
- Power BI: dashboard design and DAX measures
- Git/GitHub: portfolio documentation and version control

## Repository Structure
```text
healthcare_member_adherence_project/
├── data/
│   ├── raw/
│   └── processed/
├── docs/
│   ├── data_dictionary.md
│   └── powerbi_dashboard_build_guide.md
├── notebooks/
│   └── 01_healthcare_adherence_eda.ipynb
├── powerbi/
│   └── dashboard_requirements.md
├── sql/
│   ├── 01_create_tables.sql
│   └── 02_kpi_queries.sql
├── src/
│   └── generate_synthetic_data.py
└── README.md
```

## Dataset
The project includes synthetic files for:
- Members
- Providers
- Claims
- Medication fills
- Outreach events
- Processed member-level adherence summary

No real patient, member, or PHI data is used.

## Key Metrics
- PDC Rate: Total medication days supplied divided by 365 days, capped at 100%
- Adherence Status: Adherent if PDC >= 80%, otherwise Non-Adherent
- ER Visits
- Inpatient Visits
- Total Claim Cost
- Outreach Contact Rate

## How to Run
1. Clone the repository.
2. Install Python dependencies:
```bash
pip install pandas numpy matplotlib
```
3. Generate data:
```bash
python src/generate_synthetic_data.py
```
4. Review SQL scripts in the `sql/` folder.
5. Import `data/processed/member_adherence_summary.csv` into Power BI.
6. Build dashboard using `docs/powerbi_dashboard_build_guide.md`.

## Recommended Dashboard Pages
1. Executive Summary
2. Member Risk Segmentation
3. Outreach Performance

## Interview Explanation
I built a synthetic healthcare analytics project to analyze medication adherence and utilization patterns among chronic-condition members. The project calculates PDC-based adherence, compares utilization between adherent and non-adherent members, and evaluates outreach effectiveness. I used Python to generate and prepare the data, SQL to define KPI logic, and Power BI to design an executive-style dashboard. The business goal is to help care teams prioritize high-risk, non-adherent members for outreach.

## Disclaimer
This project uses synthetic data only and is intended for portfolio and learning purposes.
