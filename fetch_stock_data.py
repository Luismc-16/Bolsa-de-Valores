import argparse
import os
from typing import List

import pandas as pd
import requests
from requests.exceptions import RequestException

DEFAULT_SYMBOLS = ["VOLCABC1", "BUENAVC1", "ALICORC1", "FERREYC1", "CREDICORP"]
DEFAULT_EXCHANGE = "BVL"
DEFAULT_INTERVAL = "1h"
DEFAULT_OUTPUT_FILE = "acciones_peru.csv"


def fetch_symbol_data(symbol: str, exchange: str, interval: str, api_key: str) -> pd.DataFrame | None:
    url = (
        "https://api.twelvedata.com/time_series"
        f"?symbol={symbol}&exchange={exchange}&interval={interval}&apikey={api_key}"
    )

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        data = response.json()
    except RequestException as exc:
        print(f"Error de red para {symbol}: {exc}")
        return None
    except ValueError:
        print(f"Respuesta no válida JSON para {symbol}")
        return None

    if "values" not in data:
        message = data.get("message") or data.get("status") or "Error desconocido"
        print(f"No se pudieron recuperar datos para {symbol}: {message}")
        return None

    df = pd.DataFrame(data["values"])
    df["symbol"] = symbol
    return df


def save_data(frames: List[pd.DataFrame], output_path: str) -> None:
    final_df = pd.concat(frames, ignore_index=True)
    final_df.to_csv(output_path, index=False)
    print(f"Datos guardados en {output_path}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Descarga datos de acciones de la BVL desde Twelve Data y guarda un CSV.")

    parser.add_argument(
        "--api-key",
        default=os.environ.get("API_KEY"),
        help="Clave API de Twelve Data. También puede leerse desde la variable de entorno API_KEY.",
    )
    parser.add_argument(
        "--symbols",
        default=",".join(DEFAULT_SYMBOLS),
        help="Lista separada por comas de símbolos a descargar.",
    )
    parser.add_argument(
        "--exchange",
        default=DEFAULT_EXCHANGE,
        help="Código de la bolsa de valores a usar.",
    )
    parser.add_argument(
        "--interval",
        default=DEFAULT_INTERVAL,
        help="Intervalo de tiempo para los datos (por ejemplo, 1h, 1day).",
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT_FILE,
        help="Ruta de salida del archivo CSV.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if not args.api_key:
        raise SystemExit(
            "ERROR: API_KEY no encontrada. Define la variable de entorno API_KEY o usa --api-key."
        )

    symbols = [symbol.strip() for symbol in args.symbols.split(",") if symbol.strip()]
    if not symbols:
        raise SystemExit("ERROR: No se especificaron símbolos para descargar.")

    frames: List[pd.DataFrame] = []
    failed_symbols: List[str] = []

    for symbol in symbols:
        data_frame = fetch_symbol_data(symbol, args.exchange, args.interval, args.api_key)
        if data_frame is not None:
            frames.append(data_frame)
        else:
            failed_symbols.append(symbol)

    if frames:
        save_data(frames, args.output)
    else:
        print("No se recuperaron datos de ningún símbolo.")

    if failed_symbols:
        print("Símbolos fallidos:", ", ".join(failed_symbols))


if __name__ == "__main__":
    main()
