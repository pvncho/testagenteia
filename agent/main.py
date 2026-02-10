"""Stage 1 orchestrator.

For now this only validates configuration and logging.
No exchange calls and no real orders.
"""

from agent.config import CONFIG
from agent.logger import setup_logger


def main() -> None:
    logger = setup_logger(level=CONFIG.log_level)

    logger.info("Starting trading agent in STAGE 1 (bootstrap only).")
    logger.info(
        "Baseline config | exchange=%s symbol=%s timeframe=%s paper_mode=%s capital=%.2f",
        CONFIG.exchange.exchange_id,
        CONFIG.trading.symbol,
        CONFIG.trading.timeframe,
        CONFIG.trading.paper_mode,
        CONFIG.trading.initial_capital,
    )
    logger.info(
        "Risk config | risk_per_trade_pct=%.4f max_trades_per_day=%s single_position=%s stop_loss_required=%s",
        CONFIG.risk.risk_per_trade_pct,
        CONFIG.risk.max_trades_per_day,
        CONFIG.risk.allow_single_open_position,
        CONFIG.risk.stop_loss_required,
    )


if __name__ == "__main__":
    main()
