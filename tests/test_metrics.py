import unittest

from data_lab.metrics import cardinality_report, key_distribution
from data_lab.models import EventRecord


def _record(index: int, entity_id: str, category: str) -> EventRecord:
    return EventRecord(
        event_id=f"event-{index}",
        entity_id=entity_id,
        event_time="2026-01-01T00:00:00+00:00",
        ingestion_time="2026-01-01T00:00:00+00:00",
        category=category,
        region="north",
        value=float(index),
        status="valid",
        sequence_number=index,
        schema_version=1,
    )


class MetricsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.records = [
            _record(1, "entity-hot", "alpha"),
            _record(2, "entity-hot", "alpha"),
            _record(3, "entity-hot", "beta"),
            _record(4, "entity-cold", "beta"),
        ]

    def test_key_distribution_identifies_hot_key(self) -> None:
        report = key_distribution(self.records, key=lambda row: row.entity_id)

        self.assertEqual(report.hot_key, "entity-hot")
        self.assertEqual(report.max_count, 3)
        self.assertEqual(report.min_count, 1)

    def test_cardinality_report_counts_distinct_values(self) -> None:
        report = cardinality_report(
            self.records,
            fields={
                "entity_id": lambda row: row.entity_id,
                "category": lambda row: row.category,
            },
        )

        self.assertEqual(report, {"entity_id": 2, "category": 2})


if __name__ == "__main__":
    unittest.main()
