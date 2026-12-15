# CodeAlpha Task 2: Unemployment Analysis with Python

This project analyzes the supplied **Unemployment in India** dataset, as required by CodeAlpha Task 2.

## Objectives
- Clean and explore unemployment-rate data.
- Visualize unemployment trends over time.
- Compare the pre-COVID period with the COVID-19 period.
- Compare rural and urban unemployment.
- Identify regions with higher average unemployment.

## Dataset
`data/Unemployment_in_India.csv`

The supplied dataset contains region, date, frequency, estimated unemployment rate, estimated employment, labour participation rate, and area.

## Requirements
- Python 3.9 or later
- pandas
- matplotlib

## Setup and run

Open a terminal in this project folder:

```bash
python -m pip install -r requirements.txt
python main.py
```

The analysis and charts will be generated in the `outputs/` folder.

## Output files
- `cleaned_unemployment_data.csv` — cleaned dataset
- `monthly_unemployment_average.csv` — monthly average unemployment rate
- `pre_covid_vs_covid.csv` — period comparison
- `region_average_unemployment.csv` — average rate by region
- `01_monthly_unemployment_trend.png` — national trend
- `02_rural_urban_comparison.png` — rural vs urban trend
- `03_covid_comparison.png` — pre-COVID vs COVID comparison
- `04_top_regions.png` — ten regions with highest average unemployment
- `analysis_summary.txt` — key descriptive findings

## Methodology and assumptions
1. Column names are trimmed to remove accidental leading/trailing spaces.
2. Completely blank rows and records missing essential fields are removed.
3. Dates are parsed using day-first format.
4. Monthly and regional figures are simple averages of available observations.
5. For this analysis, the COVID-19 period is defined as March 2020 onward; earlier dates are treated as pre-COVID.
6. The analysis is descriptive. A difference between periods does not by itself prove that COVID-19 caused the change.

## Suggested conclusion
Use the generated charts and `analysis_summary.txt` to write your final conclusion. Discuss the change around March 2020, differences between rural and urban areas, and regional variation. Avoid claiming causation from descriptive averages alone.
