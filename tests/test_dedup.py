import unittest

from data_lab.dedup import deduplicate_by_event_id, duplicate_report
from data_lab.models import EventRecord


def _record(event_id: str, value: float = 10.0) -> EventRecord:
    return EventRecord(
        event_id=event_id,
        entity_id="entity-001",
        event_time="2026-01-01T00:00:00+00:00",
        ingestion_time="2026-01-01T00:00:00+00:00",
        category="alpha",
        region="north",
        value=value,
        status="valid",
        sequence_number=1,
        schema_version=1,
    )


class DeduplicationTests(unittest.TestCase):
    def test_report_tracks_exact_duplicate_before_and_after_counts(self) -> None:
        first = _record("event-1")
        records = [first, first, _record("event-2")]

        report = duplicate_report(records)

        self.assertEqual(report.input_record_count, 3)
        self.assertEqual(report.exact_duplicate_count, 1)
        self.assertEqual(report.conflicting_duplicate_count, 0)
        self.assertEqual(report.output_record_count, 2)

    def test_report_distinguishes_conflicting_duplicate_payload(self) -> None:
        records = [_record("event-1", 10.0), _record("event-1", 20.0)]

        report = duplicate_report(records)

        self.assertEqual(report.exact_duplicate_count, 0)
        self.assertEqual(report.conflicting_duplicate_count, 1)

    def test_deduplication_retains_first_record_for_each_event_id(self) -> None:
        first = _record("event-1", 10.0)
        records = [first, _record("event-1", 20.0), _record("event-2")]

        result = deduplicate_by_event_id(records)

        self.assertEqual(result, [first, records[2]])


if __name__ == "__main__":
    unittest.main()
