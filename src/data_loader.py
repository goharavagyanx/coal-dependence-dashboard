import pandas as pd

COLUMNS = [
    "country", "year", "iso_code", "population", "gdp",
    "coal_electricity_share_pct",
    "electricity_carbon_intensity_gco2eq_per_kwh",
    "total_energy_per_capita_kwh",
    "renewables_electricity_share_pct",
]


def load_clean_data(path="data/owid_energy.csv", min_population=1_000_000):
    """Load the OWID energy file and return a cleaned table of countries, 2000-2022."""
    df = pd.read_csv(path)

    # keep the years and columns we need
    d = df[df["year"].between(2000, 2022)][COLUMNS].copy()

    # real countries only (aggregates like "World" have no iso_code)
    countries = d[d["iso_code"].notna()].copy()

    # drop very small countries, whose shares are distorted by a single plant
    countries = countries[countries["population"] >= min_population]

    # derived column
    countries["gdp_per_capita"] = countries["gdp"] / countries["population"]

    return countries
