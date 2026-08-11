import unittest
from datetime import datetime

from data_lab.config import GeneratorConfig
from data_lab.generator import generate_offline_records, generate_stream_records


class GeneratorTests(unittest.TestCase):
    def test_offline_generator_is_repeatable(self) -> None:
        config = GeneratorConfig(seed=7, record_count=10)

        self.assertEqual(
            generate_offline_records(config),
            generate_offline_records(config),
        )

    def test_duplicate_rate_adds_duplicate_event_ids(self) -> None:
        config = GeneratorConfig(seed=7, record_count=20, duplicate_rate=0.25)

        records = generate_offline_records(config)
        ids = [record.event_id for record in records]

        self.assertEqual(len(records), 25)
        self.assertGreater(len(ids), len(set(ids)))

    def test_skew_factor_creates_a_hot_key(self) -> None:
        config = GeneratorConfig(
            seed=7,
            record_count=100,
            key_cardinality=10,
            skew_factor=0.8,
        )

        records = generate_offline_records(config)
        hot_count = sum(record.entity_id == "entity-000" for record in records)

        self.assertGreaterEqual(hot_count, 70)

    def test_stream_generator_marks_configured_records_as_late(self) -> None:
        config = GeneratorConfig(seed=7, record_count=20, late_event_rate=0.25)

        records = generate_stream_records(config)
        late_count = sum(
            datetime.fromisoformat(record.ingestion_time)
            > datetime.fromisoformat(record.event_time)
            for record in records
        )

        self.assertEqual(late_count, 5)

    def test_stream_records_follow_ingestion_order_not_event_order(self) -> None:
        config = GeneratorConfig(seed=7, record_count=20, late_event_rate=0.25)

        records = generate_stream_records(config)
        ingestion_times = [record.ingestion_time for record in records]
        event_times = [record.event_time for record in records]

        self.assertEqual(ingestion_times, sorted(ingestion_times))
        self.assertNotEqual(event_times, sorted(event_times))


if __name__ == "__main__":
    unittest.main()
