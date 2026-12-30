import plotly.express as px

from src.charts.style import apply_theme
def build_coal_trend_figure(df, selected_countries):
    """Line chart of coal share of electricity over time for the chosen countries."""
    d = df[df["country"].isin(selected_countries)]
    d = d.dropna(subset=["coal_electricity_share_pct"])

    fig = px.line(
        d,
        x="year",
        y="coal_electricity_share_pct",
        color="country",
        title="Coal share of electricity over time",
        labels={"coal_electricity_share_pct": "Coal share of electricity (%)",
                "year": "Year", "country": "Country"},
    )
    return apply_theme(fig)