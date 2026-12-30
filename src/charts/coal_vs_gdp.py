import plotly.express as px

from src.charts.style import RED, apply_theme


def build_coal_vs_gdp_figure(df, year):
    """Scatter: GDP per person vs coal share of electricity in one year."""
    d = df[df["year"] == year]
    d = d.dropna(subset=["gdp_per_capita", "coal_electricity_share_pct", "population"]).copy()

    if len(d) < 5:
        return px.scatter(title=f"Not enough GDP data for {year} (GDP ends in 2022)")

    # Spearman rank correlation, computed with pandas ranks
    rho = d["gdp_per_capita"].rank().corr(d["coal_electricity_share_pct"].rank())

    # label only the 8 biggest countries by population
    biggest = d["population"].nlargest(8).index
    d["label"] = d["country"].where(d.index.isin(biggest), "")

    fig = px.scatter(
        d,
        x="gdp_per_capita",
        y="coal_electricity_share_pct",
        size="population",
        size_max=50,
        text="label",
        hover_name="country",
        hover_data={"label": False, "population": ":,.0f",
                    "gdp_per_capita": ":,.0f", "coal_electricity_share_pct": ":.1f"},
        log_x=True,
        title=f"Coal share vs GDP per person, {year} (Spearman rho = {rho:.2f}, n = {len(d)})",
        labels={"gdp_per_capita": "GDP per person (log scale)",
                "coal_electricity_share_pct": "Coal share of electricity (%)",
                "population": "Population"},
    )
    fig.update_traces(
        marker=dict(color=RED, opacity=0.65, sizemin=6,
                    line=dict(width=1, color="white")),
        textposition="top center",
        textfont=dict(size=11),
    )
    fig.update_xaxes(
        tickvals=[500, 1000, 2000, 5000, 10000, 20000, 50000, 100000],
        ticktext=["500", "1k", "2k", "5k", "10k", "20k", "50k", "100k"],
    )
    fig.update_yaxes(range=[-5, 105])
    fig.update_layout(height=600)
    return apply_theme(fig)