from dataclasses import dataclass
from typing import Iterable

from data_lab.models import EventRecord


@dataclass(frozen=True)
class DuplicateReport:
    input_record_count: int
    exact_duplicate_count: int
    conflicting_duplicate_count: int
    output_record_count: int

    @property
    def records_removed(self) -> int:
        return self.input_record_count - self.output_record_count


def deduplicate_by_event_id(records: Iterable[EventRecord]) -> list[EventRecord]:
    retained: dict[str, EventRecord] = {}
    for record in records:
        retained.setdefault(record.event_id, record)
    return list(retained.values())


def duplicate_report(records: Iterable[EventRecord]) -> DuplicateReport:
    materialized = list(records)
    retained: dict[str, EventRecord] = {}
    exact_duplicates = 0
    conflicting_duplicates = 0

    for record in materialized:
        first = retained.get(record.event_id)
        if first is None:
            retained[record.event_id] = record
        elif record == first:
            exact_duplicates += 1
        else:
            conflicting_duplicates += 1

    return DuplicateReport(
        input_record_count=len(materialized),
        exact_duplicate_count=exact_duplicates,
        conflicting_duplicate_count=conflicting_duplicates,
        output_record_count=len(retained),
    )

