
from pathlib import Path
import sys

# Permet d'importer les modules du projet
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from dash import Dash, dcc, html, Input, Output
import plotly.graph_objects as go
from src.main import build_market_snapshot


# Themes
THEMES = {
    "light": {
        "background": "#ffffff",
        "text": "#111827",
        "border": "#cccccc",
        "template": "plotly_white"
    },
    "dark": {
        "background": "#111827",
        "text": "#ffffff",
        "border": "#475569",
        "template": "plotly_dark"
    }
}


# Base 100 comparison chart
def create_base_100_figure(snapshot, show_benchmark=True):
    inst = snapshot["instrument_base_100"]
    bm = snapshot["benchmark_base_100"]

    fig = go.Figure()

    # AAPL
    fig.add_trace(go.Scatter(
        x=[row["date"] for row in inst],
        y=[row["value"] for row in inst],
        name="AAPL"
    ))

    # SP500 (only when selected)
    if show_benchmark:
        fig.add_trace(go.Scatter(
            x=[row["date"] for row in bm],
            y=[row["value"] for row in bm],
            name="SP500"
        ))

    fig.add_hline(y=100, line_dash="dot")

    fig.update_layout(
        title="Comparaison en base 100",
        xaxis_title="Date",
        yaxis_title="Base 100"
    )

    return fig


# Dashboard application
def create_app():
    # Build the snapshot only once
    snapshot = build_market_snapshot(provider="bloomberg")

    app = Dash(__name__)

    series = snapshot["instrument_base_100"]
    first_date = series[0]["date"]
    last_date = series[-1]["date"]

    app.layout = html.Div([

        html.H1("MarketPulse"),

        html.P(
            f"Provider: {snapshot['provider']} | "
            f"{snapshot['lookback']} | {snapshot['interval']}"
        ),

        # Theme button
        html.Button(
            "Light Mode",
            id="theme-toggle-btn",
            n_clicks=1
        ),

        # Benchmark visibility
        dcc.Checklist(
            id="visible-series",
            options=[
                {"label": "Benchmark", "value": "benchmark"}
            ],
            value=["benchmark"],
            style={"marginTop": "16px"}
        ),

        # KPI cards
        html.Div([

            html.Div([
                html.H3("AAPL Return"),
                html.H2(
                    f"{snapshot['instrument_return']:+.2f} %"
                )
            ], id="card-aapl"),

            html.Div([
                html.H3("SP500 Return"),
                html.H2(
                    f"{snapshot['benchmark_return']:+.2f} %"
                )
            ], id="card-sp500"),

            html.Div([
                html.H3("Relative Performance"),
                html.H2(
                    f"{snapshot['relative_performance']:+.2f} pts"
                )
            ], id="card-relative"),

            html.Div([
                html.H3("Observed Period"),
                html.P(f"{len(series)} common dates"),
                html.P(f"{first_date} to {last_date}")
            ], id="card-period")

        ], style={
            "display": "grid",
            "gridTemplateColumns": "repeat(auto-fit, minmax(210px, 1fr))",
            "gap": "12px",
            "marginTop": "16px"
        }),

        # Chart
        dcc.Graph(
            id="base-100-graph",
            figure=create_base_100_figure(snapshot)
        )

    ], id="page")

    # Theme and benchmark callback
    @app.callback(
        Output("page", "style"),
        Output("card-aapl", "style"),
        Output("card-sp500", "style"),
        Output("card-relative", "style"),
        Output("card-period", "style"),
        Output("base-100-graph", "figure"),
        Output("theme-toggle-btn", "children"),
        Output("theme-toggle-btn", "style"),
        Input("theme-toggle-btn", "n_clicks"),
        Input("visible-series", "value")
    )
    def change_theme(n_clicks, selected_values):

        # Select theme
        mode = "light" if n_clicks % 2 == 0 else "dark"
        theme = THEMES[mode]

        page_style = {
            "padding": "24px",
            "fontFamily": "Arial, sans-serif",
            "backgroundColor": theme["background"],
            "color": theme["text"],
            "minHeight": "100vh"
        }

        card_style = {
            "border": f"1px solid {theme['border']}",
            "padding": "16px",
            "borderRadius": "8px",
            "backgroundColor": theme["background"],
            "color": theme["text"]
        }

        button_style = {
            "padding": "10px 16px",
            "cursor": "pointer",
            "backgroundColor": theme["background"],
            "color": theme["text"],
            "border": f"1px solid {theme['border']}",
            "borderRadius": "6px"
        }

        # Show or hide benchmark
        show_benchmark = (
            "benchmark" in selected_values
        )

        fig = create_base_100_figure(
            snapshot,
            show_benchmark=show_benchmark
        )

        fig.update_layout(
            template=theme["template"],
            paper_bgcolor=theme["background"],
            font=dict(color=theme["text"])
        )

        button_text = (
            "Dark Mode" if mode == "light"
            else "Light Mode"
        )

        return (
            page_style,
            card_style,
            card_style,
            card_style,
            card_style,
            fig,
            button_text,
            button_style
        )

    return app


# Run dashboard
def main():
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=8050)


if __name__ == "__main__":
    main()
