import argparse
from pathlib import Path
from typing import Sequence


JSON_TIMESTAMP_STANDARD = "ISO-8601"
PROFILE_QUERIES = (
    """
    SELECT
        COUNT(*) AS input_record_count,
        COUNT(DISTINCT entity_id) AS entity_cardinality
    FROM neutral_events
    """,
    """
    SELECT COALESCE(SUM(occurrence_count - 1), 0) AS duplicate_record_count
    FROM (
        SELECT event_id, COUNT(*) AS occurrence_count
        FROM neutral_events
        GROUP BY event_id
        HAVING COUNT(*) > 1
    )
    """,
    """
    SELECT entity_id, COUNT(*) AS record_count
    FROM neutral_events
    GROUP BY entity_id
    """,
)


def main(input_path: str) -> None:
    try:
        from pyflink.table import EnvironmentSettings, TableEnvironment
    except ImportError as error:
        raise SystemExit(
            "PyFlink is optional. Install the project with the 'flink' extra."
        ) from error

    table_env = TableEnvironment.create(EnvironmentSettings.in_batch_mode())
    source_uri = Path(input_path).resolve().as_uri()
    table_env.execute_sql(
        f"""
        CREATE TEMPORARY TABLE neutral_events (
            event_id STRING,
            entity_id STRING,
            event_time TIMESTAMP_LTZ(3),
            ingestion_time TIMESTAMP_LTZ(3),
            category STRING,
            region STRING,
            value DOUBLE,
            status STRING,
            sequence_number BIGINT,
            schema_version INT
        ) WITH (
            'connector' = 'filesystem',
            'path' = '{source_uri}',
            'format' = 'json',
            'json.timestamp-format.standard' = '{JSON_TIMESTAMP_STANDARD}'
        )
        """
    )
    for query in PROFILE_QUERIES:
        table_env.sql_query(query).execute().print()
    print(table_env.sql_query(PROFILE_QUERIES[-1]).explain())


def _cli(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_path")
    args = parser.parse_args(argv)
    main(args.input_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli())
