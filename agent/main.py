"""Stage 2 orchestrator.

- Keeps paper-mode safe defaults.
- Adds optional OHLCV connectivity check (read-only).
- Logs runtime diagnostics to avoid confusion with stale local copies.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from agent import __version__
from agent.config import CONFIG
from agent.data import DataError, OhlcvRequest, fetch_ohlcv_df
from agent.exchange import ExchangeSetupError, build_exchange
from agent.logger import setup_logger


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Trading agent bootstrap")
    parser.add_argument(
        "--check-data",
        action="store_true",
        help="Realiza una prueba read-only de descarga OHLCV (no ejecuta órdenes).",
    )
    parser.add_argument("--limit", type=int, default=200, help="Cantidad de velas para la prueba.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    logger = setup_logger(level=CONFIG.log_level)

    logger.info("Starting trading agent v%s in STAGE 2 (safe data connectivity).", __version__)
    logger.info(
        "Runtime | python=%s module=%s argv=%s",
        sys.executable,
        Path(__file__).resolve(),
        sys.argv,
    )
    logger.info(
        "Baseline config | exchange=%s symbol=%s timeframe=%s paper_mode=%s capital=%.2f",
        CONFIG.exchange.exchange_id,
        CONFIG.trading.symbol,
        CONFIG.trading.timeframe,
        CONFIG.trading.paper_mode,
        CONFIG.trading.initial_capital,
    )

    if not args.check_data:
        logger.info("Sin --check-data: ejecución de bootstrap finalizada.")
        return

    try:
        exchange = build_exchange(CONFIG.exchange)
        exchange.load_markets()
        df = fetch_ohlcv_df(
            exchange=exchange,
            request=OhlcvRequest(
                symbol=CONFIG.trading.symbol,
                timeframe=CONFIG.trading.timeframe,
                limit=args.limit,
            ),
        )
    except (ExchangeSetupError, DataError, ValueError) as exc:
        logger.error("Fallo en check de datos: %s", exc)
        return
    except Exception as exc:  # noqa: BLE001
        logger.exception("Error inesperado en check de datos: %s", exc)
        return

    logger.info(
        "OHLCV OK | rows=%s first_ts=%s last_ts=%s last_close=%.4f",
        len(df),
        df.index.min(),
        df.index.max(),
        float(df["close"].iloc[-1]),
    )


if __name__ == "__main__":
    main()
