import logging
import sys

from delta import configure_spark_with_delta_pip
from pyspark.sql import SparkSession

from config import AZURE_STORAGE_KEY, REPO_ROOT, SOURCES_YAML_PATH
from ingestion_framework.framework import run


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
    )

    packages = ",".join([
        "io.delta:delta-spark_2.13:4.0.0",
        "org.apache.hadoop:hadoop-azure:3.3.4",
        "com.microsoft.azure:azure-storage:8.6.6",
    ])

    builder = configure_spark_with_delta_pip(
        SparkSession.builder
            .appName("contoso_poc")
            .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
            .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
    )

    builder = builder.config("spark.jars.packages", packages)

    spark = builder.getOrCreate()

    spark.conf.set(
        "fs.azure.account.key.storagepoc129.blob.core.windows.net",
        AZURE_STORAGE_KEY,
        )
    run(spark, SOURCES_YAML_PATH)
    print("--- PoC finished successfully. ---")


if __name__ == "__main__":
    main()
