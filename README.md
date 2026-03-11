# Humanitarian Nutrition Analytics

This repository contains a synthetic analytics workflow for humanitarian nutrition monitoring. It combines food security indicators, CMAM performance, market prices, and supply chain metrics into a single analysis-ready dataset.

## Repository Structure

```text
humanitarian-nutrition-analytics/
│
├── data/
│   ├── raw/                    # Generated synthetic datasets
│   │   ├── food_security.csv
│   │   ├── cmam_program.csv
│   │   ├── market_prices.csv
│   │   └── supply_chain.csv
│   └── processed/
│       └── merged_dataset.csv
│
├── sql/
│   ├── database_schema.sql     # Tables & relationships
│   └── queries.sql             # Key analyses
│
├── notebooks/
│   └── analysis.ipynb          # Python notebook with full workflow
│
├── dashboards/
│   └── README.md               # Instructions for local .pbix artifact
│
├── visuals/
│   └── charts/
│       └── README.md           # Instructions for regenerating chart images
│
├── README.md
└── requirements.txt
```

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Open and run `notebooks/analysis.ipynb`.
3. Load CSV files into your SQL environment using `sql/database_schema.sql`.
4. Run `sql/queries.sql` for key analysis outputs.

## Notes

- All datasets are synthetic and intended for demonstration.
- Binary dashboard artifacts are intentionally excluded; see `dashboards/README.md`.
- Binary chart artifacts are intentionally excluded; see `visuals/charts/README.md`.
