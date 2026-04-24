# Bolsa-de-Valores

Este proyecto descarga datos de acciones de la Bolsa de Valores de Lima (BVL) usando la API de Twelve Data y guarda los resultados en un archivo CSV.

## Archivos incluidos

- `fetch_stock_data.py` — script principal para obtener los datos.
- `requirements.txt` — dependencias requeridas.
- `.github/workflows/data_fetch.yml` — workflow de GitHub Actions para ejecutar el script automáticamente.

## Requisitos

- Python 3.10+ recomendado
- `requests`
- `pandas`

## Instalación local

1. Instala las dependencias:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

2. Define tu API key de Twelve Data:

Windows PowerShell:
```powershell
$env:API_KEY = "TU_API_KEY"
```

Linux / macOS:
```bash
export API_KEY="TU_API_KEY"
```

3. Ejecuta el script:

```bash
python fetch_stock_data.py
```

### Ejecución con argumentos

Puedes cambiar símbolos, intervalos y salida directamente:

```bash
python fetch_stock_data.py --api-key TU_API_KEY --symbols VOLCABC1,BUENAVC1 --interval 1h --output acciones_peru.csv
```

## GitHub Actions

El workflow en `.github/workflows/data_fetch.yml` ejecuta el script cuando:

- se hace `push` a la rama `main`
- se ejecuta según el cron diario (`0 0 * * *`)

### Configurar secretos

En tu repositorio de GitHub, ve a:

`Settings → Secrets and variables → Actions`

Crea un secreto llamado `TWELVE_DATA_API_KEY` con tu clave de Twelve Data.

El flujo de trabajo usa ese secreto para establecer `API_KEY`.

## Archivo de salida

El resultado se guarda en `acciones_peru.csv`.

Si deseas cambiar el nombre del archivo o los símbolos, usa los argumentos del script o actualiza `fetch_stock_data.py`.

