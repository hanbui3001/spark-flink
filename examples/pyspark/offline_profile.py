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
        "neutral-offline-profile"
    ).getOrCreate()
    schema = T.StructType(
        [
            T.StructField("event_id", T.StringType(), False),
            T.StructField("entity_id", T.StringType(), False),
            T.StructField("event_time", T.TimestampType(), False),
            T.StructField("ingestion_time", T.TimestampType(), False),
            T.StructField("category", T.StringType(), True),
            T.StructField("region", T.StringType(), True),
            T.StructField("value", T.DoubleType(), True),
            T.StructField("status", T.StringType(), True),
            T.StructField("sequence_number", T.LongType(), False),
            T.StructField("schema_version", T.IntegerType(), False),
            T.StructField("attributes", T.MapType(T.StringType(), T.StringType()), True),
        ]
    )
    frame = spark.read.schema(schema).json(input_path)
    duplicates = frame.groupBy("event_id").count().filter(F.col("count") > 1)
    duplicate_record_count = duplicates.select(
        F.coalesce(F.sum(F.col("count") - 1), F.lit(0)).alias(
            "duplicate_record_count"
        )
    ).first()["duplicate_record_count"]

    print(f"input_record_count={frame.count()}")
    print(f"entity_cardinality={frame.select('entity_id').distinct().count()}")
    print(f"duplicate_record_count={duplicate_record_count}")
    frame.groupBy("entity_id").count().orderBy(F.desc("count")).show(20, False)
    frame.explain("formatted")
    spark.stop()


def _cli(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_path")
    args = parser.parse_args(argv)
    main(args.input_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli())
