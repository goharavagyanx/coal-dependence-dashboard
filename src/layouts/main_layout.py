from dash import dcc, html


def build_layout(country_names):
    return html.Div(className="page", children=[
        html.H1("Coal Dependence in Electricity"),
        html.Div(className="controls", children=[
            html.Label("Year (for the ranking)"),
            dcc.Slider(id="year-slider", min=2000, max=2022, step=1, value=2022,
                       marks={y: str(y) for y in range(2000, 2023, 5)}),
            html.Br(),
            html.Label("Countries (for the trend)"),
            dcc.Dropdown(id="country-dropdown",
                         options=country_names,
                         value=["China", "India", "United States", "Germany", "Poland"],
                         multi=True),
        ]),
        html.Div(className="card", children=[
            dcc.Graph(id="top-coal-graph"),
        ]),
        html.Div(className="card", children=[
            dcc.Graph(id="coal-trend-graph"),
        ]),
        html.Div(className="card", children=[
            dcc.Graph(id="coal-gdp-graph"),
        ]),
        html.Div(className="card", children=[
            dcc.Graph(id="coal-map-graph"),
        ]),
        html.Div(className="card", children=[
            dcc.Graph(id="coal-carbon-graph"),
        ]),
    ])