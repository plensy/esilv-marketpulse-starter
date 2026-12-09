from math import isclose
from src.main import build_market_snapshot
from src.dashboard import create_base_100_figure


def main():
    snapshot = build_market_snapshot(provider="bloomberg")
    inst = snapshot["instrument_base_100"]
    bm = snapshot["benchmark_base_100"]

    assert len(inst) >= 2
    assert [r["date"] for r in inst] == [r["date"] for r in bm]
    assert isclose(inst[0]["value"], 100.0, abs_tol=1e-9)
    assert isclose(bm[0]["value"], 100.0, abs_tol=1e-9)
    assert isclose(
        snapshot["instrument_return"] - snapshot["benchmark_return"],
        snapshot["relative_performance"],
        abs_tol=1e-9,
    )

    fig = create_base_100_figure(snapshot, show_benchmark=True)
    assert len(fig.data) == 2
    assert list(fig.data[0].x) == [r["date"] for r in inst]
    assert list(fig.data[0].y) == [r["value"] for r in inst]
    assert list(fig.data[1].x) == [r["date"] for r in bm]
    assert list(fig.data[1].y) == [r["value"] for r in bm]

    print("TD12 CLI/Dash consistency check: OK")


if __name__ == "__main__":
    main()
