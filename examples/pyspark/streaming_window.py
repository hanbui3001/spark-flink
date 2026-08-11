import argparse
from typing import Sequence


def main(input_path: str) -> None:
    try:
        from pyspark.sql import SparkSession, functions as F, types as T
    except ImportError as error:
        raise SystemExit(
            "PySpark is optional. Install the project with the 'spark' extra."
        ) from error

    spark = SparkSession.builder.master("local[*]").appName(
        "neutral-streaming-window"
    ).getOrCreate()
    schema = T.StructType(
        [
            T.StructField("event_id", T.StringType(), False),
            T.StructField("entity_id", T.StringType(), False),
            T.StructField("event_time", T.TimestampType(), False),
            T.StructField("ingestion_time", T.TimestampType(), False),
            T.StructField("category", T.StringType(), True),
            T.StructField("value", T.DoubleType(), True),
        ]
    )
    stream = spark.readStream.schema(schema).json(input_path)
    result = (
        stream.withWatermark("event_time", "2 minutes")
        .groupBy(F.window("event_time", "1 minute"), "category")
        .agg(F.count("*").alias("record_count"), F.sum("value").alias("value_sum"))
    )
    query = (
        result.writeStream.format("console")
        .outputMode("update")
        .option("truncate", False)
        .start()
    )
    query.awaitTermination()


def _cli(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_path")
    args = parser.parse_args(argv)
    main(args.input_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli())

