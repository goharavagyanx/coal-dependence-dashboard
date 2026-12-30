import numpy as np
import plotly.graph_objects as go

from src.charts.style import RED, GREY, apply_theme

X = "coal_electricity_share_pct"
Y = "electricity_carbon_intensity_gco2eq_per_kwh"


def build_coal_vs_carbon_figure(df, year):
    """Scatter of coal share vs carbon intensity of electricity, with a linear fit."""
    d = df[df["year"] == year].dropna(subset=[X, Y]).copy()

    if len(d) < 5:
        return apply_theme(go.Figure().update_layout(title=f"Not enough data for {year}"))

    slope, intercept = np.polyfit(d[X], d[Y], 1)
    r = np.corrcoef(d[X], d[Y])[0, 1]

    # label only the 5 countries with the highest carbon intensity
    top = d[Y].nlargest(5).index
    labels = d["country"].where(d.index.isin(top), "")

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=d[X], y=d[Y], mode="markers+text", name="Countries",
        text=labels, textposition="top center", textfont=dict(size=11),
        customdata=d["country"],
        marker=dict(color=RED, size=10, opacity=0.7, line=dict(width=1, color="white")),
        hovertemplate="<b>%{customdata}</b><br>Coal share: %{x:.1f}%"
                      "<br>Carbon intensity: %{y:.0f} gCO2e/kWh<extra></extra>",
    ))
    xs = np.array([0, 100])
    fig.add_trace(go.Scatter(
        x=xs, y=intercept + slope * xs, mode="lines", name="Linear fit",
        line=dict(color=GREY, width=3, dash="dash"), hoverinfo="skip",
    ))

    fig.update_layout(
        title=f"Coal share vs carbon intensity, {year} (r = {r:.2f}, n = {len(d)})",
        xaxis_title="Coal share of electricity (%)",
        yaxis_title="Carbon intensity (gCO2e per kWh)",
        height=550,
        legend=dict(orientation="h", y=1.08, x=0),
    )
    return apply_theme(fig)