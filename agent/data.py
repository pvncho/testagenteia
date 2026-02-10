"""OHLCV fetch + cleaning utilities."""

from __future__ import annotations

import math
from dataclasses import dataclass

from agent.exchange import SafeExchangeClient


class DataError(RuntimeError):
    """Raised when OHLCV data is missing or malformed."""


@dataclass(frozen=True)
class OhlcvRequest:
    symbol: str
    timeframe: str
    limit: int = 500


def fetch_ohlcv_df(exchange: SafeExchangeClient, request: OhlcvRequest):
    """Fetch OHLCV and return a cleaned pandas DataFrame indexed by UTC timestamp."""
    try:
        import pandas as pd  # type: ignore
    except ModuleNotFoundError as exc:
        raise DataError("pandas no está instalado. Instala dependencias con: pip install pandas") from exc

    rows = exchange.fetch_ohlcv(symbol=request.symbol, timeframe=request.timeframe, limit=request.limit)
    if not rows:
        raise DataError("No se recibieron velas OHLCV del exchange.")

    df = pd.DataFrame(rows, columns=["timestamp", "open", "high", "low", "close", "volume"])

    required_cols = ["timestamp", "open", "high", "low", "close", "volume"]
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        raise DataError(f"Columnas faltantes en OHLCV: {missing}")

    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True)
    df = df.drop_duplicates(subset=["timestamp"]).sort_values("timestamp")

    numeric_cols = ["open", "high", "low", "close", "volume"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=numeric_cols)

    if df.empty:
        raise DataError("Datos OHLCV vacíos después de limpieza.")

    # sanity checks
    invalid_price_rows = (
        (df["high"] < df[["open", "close", "low"]].max(axis=1))
        | (df["low"] > df[["open", "close", "high"]].min(axis=1))
        | (df[numeric_cols] < 0).any(axis=1)
    )
    df = df.loc[~invalid_price_rows].copy()

    if df.empty:
        raise DataError("Todos los datos fueron descartados por validaciones básicas.")

    # avoid +/-inf surprises in later indicator math
    df.replace([math.inf, -math.inf], pd.NA, inplace=True)
    df.dropna(subset=numeric_cols, inplace=True)

    if df.empty:
        raise DataError("Datos inválidos tras eliminar infinitos/NaN.")

    return df.set_index("timestamp")
