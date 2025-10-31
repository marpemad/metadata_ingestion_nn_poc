# Contoso Ingestion PoC

PoC de ingesta de datos con Spark y Delta Lake. El repo incluye pipelines de ejemplo que cargan fuentes CSV/JSON/OLAP a un data lake local (`_lake`) utilizando PySpark y Delta Lake.

## Requisitos
- Python 3.14 (recomendado usar `pyenv` o similar)
- Java 11+ (para ejecutar Spark)
- Pipenv o pip para gestionar dependencias

## Instalación
```bash
pipenv install
# o bien
pip install -r requirements.txt
```

## Ejecución
Lanza la PoC principal:
```bash
python metadata_ingestion/src/run.py
```
Escribe datos RAW y HUB en `_lake`, e ingiere las fuentes descritas en `metadata/sources_local.yaml`.

Si queremos guardar los datos en Azure Blob Storage debemos usar `metadata/sources_blob.yaml` y añadir el secreto del storage account de Azure.

## Configuración
- `metadata_ingestion/src/config.py`: rutas base y clave de Azure Storage que utiliza Spark.
- `metadata_ingestion/src/metadata/sources_local.yaml`: catálogo de fuentes a ingestar.

## Estructura
- `metadata_ingestion/src`: código de la PoC (`run.py`, utilidades de ingesta).
- `metadata_ingestion/data`: datos de ejemplo usados por el pipeline.
- `_lake`: carpete de salida para las tablas RAW/HUB en local.
- `notebooks`: notebooks auxiliares para exploración validacion de datos.

## Notas
- El script configura los paquetes Delta y Azure necesarios en tiempo de ejecución.
- Ajusta `SPARK_LOCAL_IP` si Spark lanza avisos sobre direcciones de loopback.
