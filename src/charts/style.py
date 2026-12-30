RED = "#d9777f"
GREY = "#9aa0a6"
BG = "#fde8ec"        # light pink
# map colour scale: low coal = light grey, high coal = deep red
MAP_SCALE = ["#ececec", "#e8c3c6", "#d9777f", "#c9505a", "#8f2d3a"]

def apply_theme(fig):
    """Apply the shared look: light pink background, clean font."""
    fig.update_layout(
        paper_bgcolor=BG,
        plot_bgcolor=BG,
        font=dict(family="Arial, sans-serif", color="#2b2b2b"),
        title_font=dict(size=18),
    )
    fig.update_xaxes(gridcolor="white")
    fig.update_yaxes(gridcolor="white")
    return fig