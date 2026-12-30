import plotly.express as px

from src.charts.style import RED, GREY, apply_theme


def build_top_coal_figure(df, year, top_n=30):
    """Ranking of countries by coal share; red = above the average, grey = below."""
    d = df[df["year"] == year].dropna(subset=["coal_electricity_share_pct"])
    mean_value = d["coal_electricity_share_pct"].mean()   # average over ALL countries that year

    d = d.sort_values(by="coal_electricity_share_pct", ascending=False).head(top_n).copy()
    d["group"] = d["coal_electricity_share_pct"].apply(
        lambda v: "Above average" if v > mean_value else "Below average"
    )

    fig = px.bar(
        d,
        x="coal_electricity_share_pct",
        y="country",
        color="group",
        color_discrete_map={"Above average": RED, "Below average": GREY},
        orientation="h",
        title=f"Top {top_n} countries by coal share of electricity, {year}",
        labels={"coal_electricity_share_pct": "Coal share of electricity (%)",
                "country": "", "group": ""},
    )
    fig.update_yaxes(autorange="reversed")
    fig.add_vline(x=mean_value, line_dash="dash", line_color="#2b2b2b",
                  annotation_text=f"Average: {mean_value:.1f}%",
                  annotation_position="top right")
    fig.update_layout(height=750)
    return apply_theme(fig)