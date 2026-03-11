# Humanitarian Nutrition & Food Security Analytics

## Overview

This repository is a ready-to-publish portfolio package tailored to humanitarian data roles (including WFP Programme Assistant – Data Assurance). It demonstrates an end-to-end analytics workflow across household food security, CMAM performance, market monitoring, and nutrition supply chain tracking.

The objective is to convert raw operational-style data into actionable indicators for decision-making.

## Repository Structure

```text
humanitarian-nutrition-analytics/
│
├── data/
│   ├── raw/
│   │   ├── food_security.csv
│   │   ├── cmam_program.csv
│   │   ├── market_prices.csv
│   │   └── supply_chain.csv
│   └── processed/
│       └── merged_dataset.csv
│
├── sql/
│   ├── database_schema.sql
│   └── queries.sql
│
├── notebooks/
│   └── analysis.ipynb
│
├── dashboards/
│   └── README.md
│
├── visuals/
│   └── charts/
│       └── README.md
│
├── generate_datasets.py
├── README.md
└── requirements.txt
```

> Note: Binary artifacts (`.pbix`, `.png`) are referenced and documented but not committed in this environment.

## Project Objectives

- Identify high-risk districts using food security indicators.
- Evaluate CMAM treatment performance (recovery/default/death trends).
- Track potential shocks through market price movements.
- Monitor supply risk using stock-on-hand and months-of-stock.

## Tools & Technologies

- **SQL** for schema design and indicator queries
- **Python** (pandas, numpy, matplotlib, seaborn) for generation + analysis
- **Power BI** for final dashboard products
- **Git/GitHub** for versioned portfolio publishing

## Datasets Included

### 1) Household Food Security (`data/raw/food_security.csv`)
- Household-level synthetic records across districts
- Key variables: `household_id`, `district`, `fcs`, `rcsi`, `hdds`, `assistance_received`

### 2) CMAM Program (`data/raw/cmam_program.csv`)
- Facility-month treatment outcomes
- Key variables: `facility`, `admissions`, `recovered`, `defaulted`, `deaths`

### 3) Market Prices (`data/raw/market_prices.csv`)
- District-level commodity prices by month
- Key variables: `market`, `commodity`, `price`, `month`

### 4) Supply Chain (`data/raw/supply_chain.csv`)
- Warehouse commodity availability and flow
- Key variables: `warehouse`, `stock_on_hand`, `monthly_distribution`, `month`

### 5) Processed Dataset (`data/processed/merged_dataset.csv`)
- District-month analytical table with core KPIs and risk labels

## Analytical Workflow

### Step 1 — Generate Synthetic Datasets

```bash
python generate_datasets.py
```

### Step 2 — Create Database Schema

Run `sql/database_schema.sql` in your SQL environment.

### Step 3 — Execute Indicator Queries

Run `sql/queries.sql` for:
- district food security indicators
- CMAM performance rates
- market trend outputs
- supply-chain risk scores

### Step 4 — Notebook Analysis

```bash
jupyter notebook notebooks/analysis.ipynb
```

The notebook covers:
1. Import datasets
2. Aggregate and merge indicators
3. Compute recovery/default rates
4. Identify high-risk districts
5. Visualize trends with matplotlib/seaborn
6. Export processed data for Power BI

## Dashboard Structure (Local Artifact)

Expected `humanitarian_dashboard.pbix` pages:
- KPI overview
- Food security maps/charts
- CMAM heatmap and trend page
- Market trend page
- Supply chain page
- Early warning risk page

See `dashboards/README.md` and `visuals/charts/README.md` for expected local file names.

## How to Run

```bash
pip install -r requirements.txt
python generate_datasets.py
jupyter notebook notebooks/analysis.ipynb
```

## Portfolio Relevance

This project demonstrates practical competencies in:
- data quality and structuring
- indicator computation for humanitarian monitoring
- data storytelling and visualization
- end-to-end analytical packaging for reporting workflows
