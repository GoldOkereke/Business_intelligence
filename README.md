# Northstar Digital — Business Intelligence & Data Analytics Hub

## Project Overview

The Business Intelligence & Data Analytics Hub is a simulated business analytics project developed for Northstar Digital, a fictional digital services company.

The project demonstrates how raw operational data can be transformed into structured, validated datasets, reliable business KPIs, analytical reports, and an interactive dashboard.

The objective is to support management decisions using evidence from sales, delivery, and expense data.

**Project type:** Portfolio simulation
**Data:** Entirely synthetic
**Tools:** Python, pandas, Excel, Streamlit, Plotly, Matplotlib

> All company names, records, transactions, and business results in this project are fictional. The project does not represent work performed for a real client.

## Business Questions

The analysis addresses the following questions:

1. How much revenue has the business generated from won deals?
2. How many deals are won, lost, and closed?
3. What is the overall sales win rate?
4. Which service categories generate the most revenue?
5. Which services have the highest observed win rates?
6. How do revenue and deal volumes change over time?
7. Which lead sources produce the strongest observed sales performance?
8. What operational patterns and data-quality issues should management investigate?

## Project Workflow

The project follows a structured analytics pipeline:

1. **Data profiling:** Examine source datasets, identify fields, inspect distributions, and detect anomalies.
2. **Data validation:** Check dates, numeric fields, missing values, duplicates, and invalid business values.
3. **Data cleaning:** Standardise categories, convert data types, and flag records requiring review.
4. **KPI definition:** Document KPI definitions, formulas, units, sources, inclusion rules, and exclusions.
5. **KPI calculation:** Calculate business metrics using the documented reporting rules.
6. **Trend analysis:** Analyse revenue, service performance, sales outcomes, and lead sources.
7. **Visualisation:** Generate charts and an interactive dashboard.
8. **Quality assurance:** Reconcile outputs and test whether the QA checks detect deliberately introduced reporting errors.

## Dataset Overview

The synthetic data pack contains three operational datasets:

| Dataset | Raw records | Purpose |
|---|---|---|
| Sales | 120 | Deal outcomes, revenue, services, and lead sources |
| Delivery | 75 | Project completion and team-size analysis |
| Expenses | 150 | Recorded business expenses |
| **Total** | **345** | |

The raw workbook also contains a README, data dictionary, and documentation of deliberate data-quality issues.

### Data-quality issues

The source data includes examples of:

- Missing values
- Duplicate identifiers
- Inconsistent category labels and casing
- Invalid dates
- Invalid numeric values
- Negative financial values
- Inconsistent business statuses

These issues are assessed and documented rather than silently treated as valid observations.

## Reporting Methodology

### Sales population

The sales reporting standard excludes duplicate-flagged records and records with invalid or missing close dates from the closed-deal population.

Only valid Won and Lost outcomes are included in the closed-deal denominator.

Revenue-based calculations additionally require valid, non-negative revenue.

A Won deal remains a win even when its revenue is missing. This distinction prevents revenue completeness from changing the reported win rate.

### Key reporting populations

| Measure | Result |
|---|---|
| Valid closed deals | 117 |
| Won deals | 71 |
| Won deals with valid revenue | 70 |
| Total won revenue | $258,540.48 |
| Win rate | 60.68% |
| Average won deal value | $3,693.44 |

The average won deal value uses the 70 wins with valid revenue, not all 71 Won deals.

The difference is one Won deal, `NS-0024`, whose revenue is missing.

### Non-sales metrics

The current implementation calculates expense totals, project completion rate, and average team size using their respective cleaned datasets, including records flagged for duplicate review.

Consequently, duplicate handling is not identical across all three datasets. This is documented as a methodology limitation rather than presented as a universal exclusion rule.

## Key Findings

### Revenue performance

- Total recorded won revenue is **$258,540.48**.
- AI Automation contributes the largest revenue share at approximately **39.86%**.
- AI Automation and Web Development together account for approximately **66.82%** of won revenue.
- Revenue varies considerably across the observed months.

### Service performance

- Web Development has the highest observed service win rate at approximately **62.96%**.
- AI Automation generates the highest total revenue.
- AI Automation's revenue leadership is associated with a higher average revenue-bearing deal value, rather than the highest observed win rate.

### Lead-source performance

- Email has the highest observed win rate at approximately **78.26%**.
- Referral generates the largest total revenue among the lead sources.
- Website has the highest average revenue-bearing deal value among the lead sources.

These are descriptive findings from a synthetic dataset. They should be treated as hypotheses for further investigation, not proof of causal relationships or statistically significant differences.

## Dashboard

![Northstar dashboard overview](screenshots/dashboard_overview.png)

The Streamlit dashboard provides interactive exploration of business performance.

Available functionality includes:

- Date-range filtering
- Service-category filtering
- Revenue and sales KPI summaries
- Monthly revenue analysis
- Revenue by service
- Service win-rate comparisons
- Service performance detail table

Lead-source results are produced by the trend-analysis workbook (`Performance_By_Lead_Source`) and printed by `generate_insight_tables.py`; they are not currently surfaced in the dashboard.

## Quality Assurance

The project includes automated checks for:

- Required output files
- Required trend-analysis workbook sheets
- Revenue reconciliation across reporting tables
- Closed-deal and Won-deal population counts
- Valid-revenue win counts
- KPI dictionary-to-results consistency
- KPI names and units
- Independent verification of key sales KPIs

The QA process also includes negative testing.

Two deliberate faults were injected into temporary copies of the KPI results:

1. The win rate was changed to an incorrect value.
2. The Average Team Size KPI row was removed.

Both faults were detected, and the QA script exited with a failure status. The temporary test directory was subsequently removed.

The original project passed QA after these tests.

## Project Structure

```
northstar/
├── northstar_project4_raw_business_data.xlsx   Raw source workbook (never modified)
├── profile_data.py                             Profiling and duplicate/category investigation
├── validate_data.py                            Date and numeric validation
├── clean_data.py                               Cleaning pipeline
├── northstar_project4_cleaned_data.xlsx        Cleaned workbook (generated)
├── test_clean_data.py                          Post-cleaning checks
├── kpi_dictionary.py                           KPI definitions
├── northstar_kpi_dictionary.csv                KPI dictionary (generated)
├── calculate_kpis.py                           KPI calculation
├── northstar_kpi_results.csv                   KPI results (generated)
├── trend_analysis.py                           Trend and segmentation tables
├── northstar_trend_analysis.xlsx               Analysis workbook (generated)
├── visualise_trends.py                         Static chart generation
├── monthly_revenue.png                         Chart (generated)
├── revenue_by_service.png                      Chart (generated)
├── win_rate_by_service.png                     Chart (generated)
├── generate_insight_tables.py                  Prints the four analysis tables
├── app.py                                      Streamlit dashboard
├── validate_dashboard.py                       Dashboard figure reconciliation
├── final_qa.py                                 End-to-end QA audit
├── screenshots/
│   └── dashboard_overview.png                  Dashboard screenshot
├── requirements.txt                            Dependencies (pinned)
├── .gitignore
└── README.md
```

## Running the Project

### 1. Install Python dependencies

```
pip install -r requirements.txt
```

### 2. Generate the cleaned datasets and analytical outputs

Run the scripts in this order. Each step writes the file the next one depends on.

```
python profile_data.py             # profiling report (no files written)
python validate_data.py            # invalid dates / numerics report
python clean_data.py               # -> northstar_project4_cleaned_data.xlsx
python test_clean_data.py          # checks the cleaned workbook
python kpi_dictionary.py           # -> northstar_kpi_dictionary.csv
python calculate_kpis.py           # -> northstar_kpi_results.csv
python trend_analysis.py           # -> northstar_trend_analysis.xlsx
python visualise_trends.py         # -> three chart files
python generate_insight_tables.py  # prints the four analysis tables
```

These nine commands plus the two verification scripts in step 4 are the complete pipeline: **11 scripts in total**. `app.py` is the only script not run as part of it — it is the dashboard, launched separately in step 3.

### 3. Launch the dashboard

```
python -m streamlit run app.py
```

`python -m streamlit run app.py` is used instead of `streamlit run app.py` because the Streamlit executable is not always on `PATH` when the package is installed for a single user. The dashboard then serves at `http://localhost:8501`.

### 4. Run final quality assurance

```
python validate_dashboard.py
python final_qa.py
```

A successful run should complete with exit code `0`.

## Limitations

- The data is synthetic and does not establish real-world business performance.
- The analysis is descriptive, not causal.
- The observed win-rate differences have not been established as statistically significant.
- Duplicate-handling rules differ between sales and non-sales metrics.
- The `XL` project-size category remains an unmapped value in the cleaned delivery dataset.
- Missing and invalid source values can limit the interpretation of individual metrics.
- The dashboard is a portfolio demonstration, not a production business intelligence deployment.

## Skills Demonstrated

- Data profiling and quality assessment
- Data cleaning and validation
- Python and pandas
- KPI design and documentation
- Business performance analysis
- Revenue and sales trend analysis
- Data visualisation
- Interactive dashboard development
- Automated QA and reconciliation
- Management reporting and evidence-based recommendations

## Project Outcome

This project demonstrates an end-to-end analytical workflow: transforming imperfect operational data into documented, reproducible, and quality-checked business intelligence outputs.
