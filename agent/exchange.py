"""Safe ccxt exchange wrapper.

This module is intentionally minimal and focused on read-only operations for stage 2.
No withdrawals and no live order placement here.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from agent.config import ExchangeConfig


class ExchangeSetupError(RuntimeError):
    """Raised when exchange client cannot be created safely."""


@dataclass
class SafeExchangeClient:
    """Small wrapper around a ccxt exchange instance with safe defaults."""

    client: Any

    def load_markets(self) -> dict[str, Any]:
        return self.client.load_markets()

    def fetch_ohlcv(self, symbol: str, timeframe: str, limit: int = 500) -> list[list[float]]:
        if limit <= 0:
            raise ValueError("limit must be > 0")
        return self.client.fetch_ohlcv(symbol=symbol, timeframe=timeframe, limit=limit)


SAFE_EXCHANGE_OPTIONS = {
    "defaultType": "spot",
    "adjustForTimeDifference": True,
}


def build_exchange(config: ExchangeConfig) -> SafeExchangeClient:
    """Create ccxt exchange client from configuration with defensive checks."""
    try:
        import ccxt  # type: ignore
    except ModuleNotFoundError as exc:
        raise ExchangeSetupError(
            "ccxt no está instalado. Instala dependencias con: pip install ccxt pandas numpy pandas-ta"
        ) from exc

    if not hasattr(ccxt, config.exchange_id):
        raise ExchangeSetupError(f"Exchange '{config.exchange_id}' no soportado por ccxt.")

    exchange_class = getattr(ccxt, config.exchange_id)

    params = {
        "enableRateLimit": config.enable_rate_limit,
        "timeout": config.timeout_ms,
        "options": SAFE_EXCHANGE_OPTIONS,
    }

    if config.api_key:
        params["apiKey"] = config.api_key
    if config.api_secret:
        params["secret"] = config.api_secret

    client = exchange_class(params)

    # Stage 2 keeps this wrapper read-only in behavior.
    return SafeExchangeClient(client=client)
