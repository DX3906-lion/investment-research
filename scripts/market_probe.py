"""Run in the SuperMind research kernel. No orders or account access."""
import datetime as dt
from pathlib import Path
import pandas as pd

FIELDS = ["open", "high", "low", "close", "volume", "turnover"]


def prepare(raw):
    df = raw[FIELDS].copy()
    df.index = pd.to_datetime(df.index, errors="raise").normalize()
    if df.index.hasnans or not df.index.is_unique:
        raise ValueError("Missing or duplicate dates")
    df = df.sort_index().apply(pd.to_numeric, errors="raise")
    if len(df) < 179 or df.isna().any().any() or df.abs().isin([float("inf")]).any().any():
        raise ValueError("Need 179 valid daily bars")
    if (df <= 0).iloc[:, :4].any().any() or (df.iloc[:, 4:] < 0).any().any():
        raise ValueError("Invalid price or volume")
    if (df.high < df[["open", "close"]].max(axis=1)).any() or (df.low > df[["open", "close"]].min(axis=1)).any():
        raise ValueError("Inconsistent OHLC")
    for n in (5, 10, 20, 60):
        df["MA%d" % n] = df.close.rolling(n).mean()
    return df.tail(120)


def main(folder):
    from mindgo_api import get_price
    now = dt.datetime.utcnow() + dt.timedelta(hours=8)
    end = now.date() - dt.timedelta(days=int(now.hour < 16))
    path = Path(folder)
    path.mkdir(exist_ok=False)
    results = []
    for symbol in ("588000.SH", "588710.SH", "512480.SH", "510300.SH"):
        print("Querying", symbol, end)
        raw = get_price(symbol, start_date=None, end_date=str(end), fre_step="1d",
                        fields=FIELDS, fq="pre", bar_count=179, skip_paused=False)
        df = prepare(raw)
        if df.index[-1].date() > end:
            raise ValueError("Unexpected future bar")
        df.to_csv(str(path / (symbol + ".csv")), index_label="date")
        results.append([symbol, len(df), df.index[0].date(), df.index[-1].date()])
    report = pd.DataFrame(results, columns=["symbol", "rows", "first", "last"])
    print(report.to_string(index=False))
    report.to_csv(str(path / "summary.csv"), index=False)


if __name__ == "__main__":
    main("probe_" + dt.datetime.utcnow().strftime("%Y%m%d%H%M%S%f"))
