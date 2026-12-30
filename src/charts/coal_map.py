import plotly.express as px

from src.charts.style import BG, MAP_SCALE, apply_theme


def build_coal_map_figure(df, year):
    """World map coloured by coal share of electricity in one year."""
    d = df[df["year"] == year]
    d = d.dropna(subset=["coal_electricity_share_pct"])

    fig = px.choropleth(
        d,
        locations="iso_code",
        color="coal_electricity_share_pct",
        hover_name="country",
        color_continuous_scale=MAP_SCALE,
        range_color=(0, 100),
        title=f"Coal share of electricity by country, {year}",
        labels={"coal_electricity_share_pct": "Coal share (%)"},
    )
    fig.update_geos(
        bgcolor=BG,            # the sea
        showcountries=True,
        countrycolor="white",  # thin white borders
        showland=True,
        landcolor="#f7f7f7",   # countries with no data
        showframe=False,
        projection_type="natural earth",
    )
    fig.update_layout(height=550, margin=dict(l=0, r=0, t=50, b=0))
    return apply_theme(fig)