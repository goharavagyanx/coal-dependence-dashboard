from dash import Input, Output

from src.charts.top_coal_countries import build_top_coal_figure
from src.charts.coal_trend import build_coal_trend_figure
from src.charts.coal_vs_gdp import build_coal_vs_gdp_figure
from src.charts.coal_map import build_coal_map_figure
from src.charts.coal_vs_carbon import build_coal_vs_carbon_figure

def register_callbacks(app, countries):
    @app.callback(
        Output("top-coal-graph", "figure"),
        Input("year-slider", "value"),
    )
    def update_top_coal(year):
        return build_top_coal_figure(countries, year)

    @app.callback(
        Output("coal-trend-graph", "figure"),
        Input("country-dropdown", "value"),
    )
    def update_trend(selected):
        return build_coal_trend_figure(countries, selected or [])

    @app.callback(
        Output("coal-gdp-graph", "figure"),
        Input("year-slider", "value"),
    )
    def update_coal_gdp(year):
        return build_coal_vs_gdp_figure(countries, year)
    @app.callback(
        Output("coal-map-graph", "figure"),
        Input("year-slider", "value"),
    )
    def update_coal_map(year):
        return build_coal_map_figure(countries, year)
    @app.callback(
        Output("coal-carbon-graph", "figure"),
        Input("year-slider", "value"),
    )
    def update_coal_carbon(year):
        return build_coal_vs_carbon_figure(countries, year)