"""Global configuration for the trading agent.

Stage 1 baseline:
- Market: BTC/USDT
- Exchange: binance
- Timeframe: 1h
- Initial capital: 10,000 USDT (paper mode)
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ExchangeConfig:
    exchange_id: str = "binance"
    api_key: str | None = None
    api_secret: str | None = None
    enable_rate_limit: bool = True
    timeout_ms: int = 10_000


@dataclass(frozen=True)
class TradingConfig:
    symbol: str = "BTC/USDT"
    timeframe: str = "1h"
    initial_capital: float = 10_000.0
    paper_mode: bool = True


@dataclass(frozen=True)
class RiskConfig:
    risk_per_trade_pct: float = 0.01
    max_trades_per_day: int = 3
    allow_single_open_position: bool = True
    stop_loss_required: bool = True


@dataclass(frozen=True)
class AppConfig:
    exchange: ExchangeConfig = ExchangeConfig()
    trading: TradingConfig = TradingConfig()
    risk: RiskConfig = RiskConfig()
    log_level: str = "INFO"


CONFIG = AppConfig()
