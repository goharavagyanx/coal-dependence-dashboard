from dash import Dash

from src.data_loader import load_clean_data
from src.layouts.main_layout import build_layout
from src.callbacks.callbacks import register_callbacks

countries = load_clean_data()

app = Dash(__name__)
app.layout = build_layout(sorted(countries["country"].unique()))
register_callbacks(app, countries)

if __name__ == "__main__":
    app.run(debug=True)