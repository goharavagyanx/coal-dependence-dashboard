# Coal Dependence in Electricity: Interactive Dashboard

An interactive Dash dashboard that explores which countries still rely on coal
for electricity, how that has changed since 2000, and how it relates to wealth
and carbon intensity. Built with **Python, Pandas, Plotly and Dash**.

Repository: https://github.com/goharavagyanx/coal-dependence-dashboard

## Research questions
1. Which countries depend most on coal for electricity?
2. How has coal dependence changed between 2000 and 2022?
3. Do richer countries use less coal?
4. Where in the world is coal concentrated?
5. Does a higher coal share mean dirtier electricity?

## Key findings (2000–2022, 160 countries with at least 1 million people)
- The average coal share fell from **15.3% to 12.5%**; countries above 50% coal fell from **20 to 12**.
- All of the top 30 countries in 2022 are above the 12.5% average. Botswana, Mongolia and South Africa lead.
- The US fell from 52% to 19% and China from 78% to 61%, while India rose from 68% to 75%.
- Wealth is only weakly related to coal use (Spearman ρ = 0.28 in 2022).
- Coal share is positively related to carbon intensity (r = 0.37 in 2022) but explains only ~14% of the differences, since gas and oil grids are also carbon-intensive.
- These are associations, not proof of causation.

## Dashboard

**1. Ranking.** Top countries by coal share; the dashed line is the average.
![Ranking](docs/ranking_2022.png)

**2. Trend.** Coal share over time for selected countries.
![Trend](docs/trend.png)

**3. Coal vs GDP per person.** Bubble size is population.
![Coal vs GDP](docs/coal_vs_gdp_2022.png)

**4. World map.**
![Map](docs/map_2022.png)

**5. Coal share vs carbon intensity.**
![Coal vs carbon](docs/coal_vs_carbon_2022.png)

The dashboard also has KPI cards, a year slider and a country dropdown.

## Data
[Our World in Data, Energy dataset](https://catalog.ourworldindata.org/energy/owid_energy/)
(`data/owid_energy.csv`, with the codebook).

Cleaning: years 2000–2022; real countries only (rows with an ISO code, so no
"World" or regional aggregates); population of at least 1 million; GDP per
person derived from GDP and population. Missing values are not imputed.
GDP data ends in 2022.

## Install and run
```bash
git clone https://github.com/goharavagyanx/coal-dependence-dashboard.git
cd coal-dependence-dashboard
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:8050 in your browser.

## Project structure
```
app.py                    starts the app
data/                     dataset and codebook
docs/                     chart images used in this README
eda/eda.ipynb             exploratory data analysis
src/data_loader.py        loading and cleaning
src/charts/               one file per visualization
src/layouts/              page layout
src/callbacks/            interactivity
assets/style.css          styling
```

## Limitations
Countries under 1 million people are excluded; GDP ends in 2022; correlations
do not show causation.

## Data credit
Data from Our World in Data (sources include Ember, the Energy Institute and
the Maddison Project). Check the dataset's license and cite it if you reuse the data.