# Sales Report Automation Demo

This repository is an anonymized demo project that shows how a business reporting workflow can be automated with Python and Excel.

The project is inspired by real-world reporting automation work, but it does **not** contain any private company code, customer data, internal business logic, credentials, or production files. All data in this repository is synthetic and created only for demonstration purposes.

## Project Overview

The demo reads a sales Excel file, cleans and validates the data, creates summary tables, and exports a new Excel report with aggregated KPIs.

It demonstrates a common business automation workflow:

```text
Raw Excel data
→ data validation and cleaning
→ KPI calculations
→ seller/project summaries
→ Excel report generation
```

## Repository Structure

```text
.
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── sample_sales_data.xlsx
│   └── sample_output_report.xlsx
├── src/
│   ├── process_sales_report.py
│   ├── generate_summary.py
│   ├── email_config_example.py
│   └── __init__.py
├── notebooks/
│   └── report_analysis_demo.ipynb
└── docs/
    └── project_overview.md
```

## Features

- Reads sales data from Excel
- Validates required columns
- Cleans date and revenue fields
- Calculates core business KPIs
- Groups results by seller, project, and region
- Generates Excel summary reports
- Includes synthetic sample input and output files
- Uses a safe example email configuration without real credentials

## Example Input Columns

The synthetic input file contains columns such as:

```text
Order ID
Date
Seller
Project
Region
Status
Revenue
```

Example statuses:

```text
Sold
Cancelled
Rejected
Saved
```

## Output Report

The generated report includes summary sheets such as:

```text
Raw Data
Seller Summary
Project Summary
Region Summary
```

The included `data/sample_output_report.xlsx` shows the type of report the automation can produce.

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

From the project root, run:

```bash
python src/process_sales_report.py
```

This will read:

```text
data/sample_sales_data.xlsx
```

and create:

```text
data/generated_sales_report.xlsx
```

## What This Project Demonstrates

This project demonstrates the ability to:

- automate repetitive Excel reporting workflows
- structure a small Python automation project
- process tabular business data
- calculate KPIs from raw operational data
- generate reusable report outputs
- separate private business logic from public portfolio code
- present real-world automation experience safely and professionally

## Privacy and Confidentiality

This is a public portfolio-safe demo.

The repository does **not** include:

- real customer data
- real employee data
- real company files
- internal business rules
- SharePoint links
- email credentials
- production scripts
- private report templates

The purpose is to demonstrate the technical approach using synthetic data only.

## Technologies Used

- Python
- pandas
- openpyxl
- Excel
- Jupyter Notebook

## Portfolio Context

This type of automation is useful in business environments where teams manually process recurring Excel reports. Automating these workflows can reduce manual work, improve consistency, and make reporting faster and more reliable.
