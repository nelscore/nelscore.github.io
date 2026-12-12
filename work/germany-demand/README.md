# Germany accommodation demand, 2016–2025

[Open the interactive dashboard](https://nelscore.github.io/work/germany-demand/) · [Download the Excel workbook](demand.xlsx)

![Annual guest nights, 2016–2025](germany-demand-chart.png)

**Decision.** Should a hotel operator use the national recovery as a reason to expand capacity? Germany recorded 497.4m guest nights in 2025. The rebound looks very different depending on the comparison year. Versus 2020 the increase was 64.5%. Versus 2019 it was 0.36%. Evaluate monthly occupancy, available rooms, achieved rates and margins in the target city before committing to additional rooms.

**Source and grain.** One calendar year per row. Arrivals and guest nights are in millions, rounded to one decimal place. Transcribed the ten rows of “Die letzten zehn Jahre”, Deutsche Statistik, sourced to Statistisches Bundesamt (Destatis), GENESIS table 45412-0001, Datenlizenz Deutschland – Namensnennung – Version 2.0. Includes accommodation providers with at least ten beds or campsites with at least ten pitches. An arrival is a check-in and a person can check in more than once. Nights measure volume. Price, available capacity, occupancy and unique people cannot be recovered from these totals.

Source: https://deutsche-statistik.de/tourismus/
Official table: https://genesis.destatis.de/datenbank/online/statistic/45412/table/45412-0001
Licence: https://www.govdata.de/dl-de/by-2-0

**Reproduce.** With Python 3 and pandas installed, run `python analyze.py` from this folder. SQLite is built into Python. The script sorts rows by year, checks coverage, positivity and uniqueness, computes the metrics in SQL, independently calculates them in pandas, compares both results and exports metrics.csv. Open exploration.ipynb from this folder in Jupyter for the decision walkthrough. Open demand.xlsx for a formula-based review. The website contains the dashboard. All are AI-assisted portfolio materials. AI generated the analysis code, wrote the dashboard and ran the reconciliation checks.

| Field | Definition |
|---|---|
| year | Calendar year, primary key |
| arrivals_m | Guest check-ins, millions |
| nights_m | Guest nights, millions |
| stay_days | Nights divided by arrivals, in nights per arrival |
| growth_pct | 100 × (current nights / prior-year nights − 1). First year blank. |
| index_2019 | 100 × annual guest nights / guest nights in 2019 |

**Sensitivity.** The 2019–2025 difference is about 1.8m nights. Allowing each rounded count to vary by 0.05m gives an increase of approximately 1.70–1.90m. This is a rounding interval, not a sampling confidence interval. The early-pandemic trough is a poor base for a capacity business case. The ratio of total nights to arrivals increased in 2020 despite the drop in volume. Annual aggregates cannot establish which guest segments stayed longer.

**Quality investigation.** The preliminary Destatis release gave 496.1m nights for 2024. The later table reports 496,031,775, rounding to 496.0m. Use one vintage across the time series. Never silently join preliminary rounded totals to later annual estimates. Preliminary source: https://www.destatis.de/DE/Presse/Pressemitteilungen/2025/02/PD25_053_45412.html

**Interview prompts with checks.** Why does 2025 growth display 0.28%? Divide 497.4 by 496.0, subtract one and multiply by 100. Why not average annual stay lengths across years? A pooled estimate weights years by arrivals. Why avoid a significance claim? There is no defined sampling model or counterfactual in these ten annual totals. What would change the recommendation? A sustained capacity constraint with positive contribution margin in the specific destination.
