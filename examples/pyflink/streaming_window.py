import argparse
from pathlib import Path
from typing import Sequence


JSON_TIMESTAMP_STANDARD = "ISO-8601"


def main(input_path: str) -> None:
    try:
        from pyflink.table import EnvironmentSettings, TableEnvironment
    except ImportError as error:
        raise SystemExit(
            "PyFlink is optional. Install the project with the 'flink' extra."
        ) from error

    table_env = TableEnvironment.create(EnvironmentSettings.in_streaming_mode())
    source_uri = Path(input_path).resolve().as_uri()
    table_env.execute_sql(
        f"""
        CREATE TEMPORARY TABLE neutral_events (
            event_id STRING,
            entity_id STRING,
            event_time TIMESTAMP_LTZ(3),
            category STRING,
            value DOUBLE,
            WATERMARK FOR event_time AS event_time - INTERVAL '2' MINUTE
        ) WITH (
            'connector' = 'filesystem',
            'path' = '{source_uri}',
            'format' = 'json',
            'json.timestamp-format.standard' = '{JSON_TIMESTAMP_STANDARD}'
        )
        """
    )
    result = table_env.sql_query(
        """
        SELECT
            window_start,
            window_end,
            category,
            COUNT(*) AS record_count,
            SUM(value) AS value_sum
        FROM TABLE(
            TUMBLE(TABLE neutral_events, DESCRIPTOR(event_time), INTERVAL '1' MINUTE)
        )
        GROUP BY window_start, window_end, category
        """
    )
    result.execute().print()


def _cli(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_path")
    args = parser.parse_args(argv)
    main(args.input_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli())
