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

## Etapa 2 (actual)
Incluye:
- Configuración centralizada con dataclasses.
- Logger con salida a consola y archivo.
- Wrapper `ccxt` seguro y enfocado en operaciones de lectura (`load_markets`, `fetch_ohlcv`).
- `data.py` para descargar y limpiar OHLCV en `pandas` (timestamps UTC, deduplicación, validaciones básicas).
- `main.py` con modo `--check-data` para validar conectividad y datos sin ejecutar órdenes.

## Instalación rápida

```bash
pip install -r requirements.txt
```

## Ejecución

Bootstrap (sin tocar exchange):

```bash
python -m agent.main
```

Prueba read-only de datos OHLCV:

```bash
python -m agent.main --check-data --limit 200
```

## Troubleshooting (tu caso)
Si `python -m agent.main --check-data --limit 200` no cambia el comportamiento y ves mensajes de "STAGE 1", estás ejecutando una copia vieja del código.

1. Verifica que estés en la carpeta correcta:
   ```bash
   cd C:\Users\Pancho\Documents\Programacion\agenteIA\testagenteia
   ```
2. Actualiza el repo:
   ```bash
   git pull
   ```
3. Reinstala dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Ejecuta de nuevo y revisa la línea `Runtime | ... module=... argv=[...]` para confirmar que usa este `main.py`.

## Windows: error de ruta común
Si ves:

```text
cd testagentia
El sistema no puede encontrar la ruta especificada.
```

es un typo en el nombre de carpeta. La ruta correcta es `testagenteia`.

## Nota de seguridad
- En esta etapa no se envían órdenes y no hay retiros.
- `--check-data` solo lee mercados y velas.
