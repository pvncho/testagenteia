# Trading Agent (Python + ccxt)

Construcción por etapas con foco en claridad, modularidad y riesgo.

## Baseline confirmado
- Mercado: `BTC/USDT`
- Exchange: `binance`
- Timeframe: `1h`
- Capital simulado: `10,000 USDT`

## Estructura

```text
agent/
 ├── config.py
 ├── exchange.py
 ├── data.py
 ├── indicators.py
 ├── strategy.py
 ├── risk.py
 ├── executor.py
 ├── backtest.py
 ├── logger.py
 └── main.py
```

## Etapa 1 (bootstrap)
Incluye:
- Configuración centralizada con dataclasses.
- Logger con salida a consola y archivo.
- `main.py` que valida baseline y muestra configuración/riesgo.
- Módulos restantes creados como scaffold para completar en etapas siguientes.

## Ejecución

```bash
python -m agent.main
```

## Nota de seguridad
En esta etapa no se envían órdenes y no hay conexión a exchange.
