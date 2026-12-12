import plotly.graph_objects as go
from dash import Dash, dcc, html

from main import PROVIDER_LABELS, build_market_snapshot

app = Dash(__name__)

snapshot = build_market_snapshot()

provider = PROVIDER_LABELS[snapshot["provider"]]
access_mode = snapshot["access_mode"]
lookback = snapshot["lookback"]
interval = snapshot["interval"]

instrument = snapshot["instrument"]
benchmark = snapshot["benchmark"]

instrument_return = snapshot["instrument_return"]
benchmark_return = snapshot["benchmark_return"]
relative_performance = snapshot["relative_performance"]

instrument_base_100 = snapshot["instrument_base_100"]
benchmark_base_100 = snapshot["benchmark_base_100"]


def summary_group(items, *, minimum_width, label, value_size):
    return html.Dl(
        [
            html.Div(
                [
                    html.Dt(title, style={"fontSize": "0.86rem", "color": "#475569"}),
                    html.Dd(
                        value,
                        style={
                            "margin": "0.28rem 0 0",
                            "fontSize": value_size,
                            "fontWeight": 650,
                        },
                    ),
                ],
                style={"padding": "1rem", "background": "#eef3f8", "borderRadius": "0.65rem"},
            )
            for title, value in items
        ],
        **{"aria-label": label},
        style={
            "display": "grid",
            "gridTemplateColumns": f"repeat(auto-fit, minmax(min(100%, {minimum_width}), 1fr))",
            "gap": "0.7rem",
            "margin": "1rem 0",
        },
    )


context = summary_group(
    [
        ("Provider", f"{provider} - {access_mode}"),
        ("Instrument", f"{instrument['ticker']} - {instrument['name']}"),
        ("Benchmark", f"{benchmark['ticker']} - {benchmark['name']}"),
        ("Lookback", lookback),
        ("Interval", interval),
    ],
    minimum_width="11rem",
    label="Comparison context",
    value_size="1rem",
)

performance = summary_group(
    [
        ("Instrument return", f"{instrument_return:+.2f}%"),
        ("Benchmark return", f"{benchmark_return:+.2f}%"),
        ("Relative performance", f"{relative_performance:+.2f} pp"),
    ],
    minimum_width="10rem",
    label="Performance",
    value_size="1.7rem",
)

figure = go.Figure()

figure.add_trace(
    go.Scatter(
        x=[row["date"] for row in instrument_base_100],
        y=[row["value"] for row in instrument_base_100],
        mode="lines",
        name=instrument["ticker"],
        line={"color": "#1853b2", "width": 3},
    )
)

figure.add_trace(
    go.Scatter(
        x=[row["date"] for row in benchmark_base_100],
        y=[row["value"] for row in benchmark_base_100],
        mode="lines",
        name=benchmark["ticker"],
        line={"color": "#a4490c", "width": 3, "dash": "dash"},
    )
)

figure.update_layout(
    template="plotly_white",
    title={"text": "Instrument vs Benchmark - Base 100", "x": 0.06},
    xaxis_title="Date",
    yaxis_title="Base 100",
    hovermode="x unified",
    legend={"orientation": "h", "x": 0, "y": 1.06, "yanchor": "bottom"},
    margin={"l": 58, "r": 30, "t": 105, "b": 55},
)
figure.update_yaxes(tickformat=".2f")

app.title = "MarketPulse | Market comparison"
app.layout = html.Main(
    [
        html.H1("MarketPulse", style={"margin": "0", "fontSize": "2.5rem"}),
        context,
        performance,
        dcc.Graph(figure=figure, config={"displaylogo": False, "responsive": True}),
    ],
    style={
        "color": "#14233b",
        "fontFamily": "system-ui, sans-serif",
        "margin": "0 auto",
        "maxWidth": "75rem",
        "padding": "1.5rem",
    },
)


if __name__ == "__main__":
    app.run(debug=False)
