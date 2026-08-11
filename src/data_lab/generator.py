from dataclasses import replace
from datetime import datetime, timedelta, timezone
import random

from data_lab.config import GeneratorConfig
from data_lab.models import EventRecord


_START_TIME = datetime(2026, 1, 1, tzinfo=timezone.utc)
_CATEGORIES = ("alpha", "beta", "gamma", "delta")
_REGIONS = ("north", "south", "east", "west")
_STATUSES = ("valid", "pending", "invalid")


def _entity_id(rng: random.Random, config: GeneratorConfig) -> str:
    if config.key_cardinality <= 1 or rng.random() < config.skew_factor:
        return "entity-000"
    index = rng.randrange(1, config.key_cardinality)
    return f"entity-{index:03d}"


def _base_records(config: GeneratorConfig, streaming: bool) -> list[EventRecord]:
    rng = random.Random(config.seed)
    late_count = round(config.record_count * config.late_event_rate) if streaming else 0
    late_indexes = set(rng.sample(range(config.record_count), late_count))
    records: list[EventRecord] = []

    for index in range(config.record_count):
        event_time = _START_TIME + timedelta(seconds=index)
        ingestion_offset = index
        if streaming and config.burst_multiplier > 1 and index >= config.record_count // 2:
            ingestion_offset = config.record_count // 2 + (
                (index - config.record_count // 2) // config.burst_multiplier
            )
        ingestion_time = _START_TIME + timedelta(seconds=ingestion_offset)
        if index in late_indexes:
            ingestion_time = event_time + timedelta(minutes=5)

        records.append(
            EventRecord(
                event_id=f"event-{index:06d}",
                entity_id=_entity_id(rng, config),
                event_time=event_time.isoformat(),
                ingestion_time=ingestion_time.isoformat(),
                category=rng.choice(_CATEGORIES),
                region=rng.choice(_REGIONS),
                value=round(rng.uniform(1.0, 1000.0), 2),
                status=rng.choice(_STATUSES),
                sequence_number=index,
                schema_version=1 if index < config.record_count // 2 else 2,
                attributes={"source": "neutral-generator"},
            )
        )
    return records


def _append_duplicates(
    records: list[EventRecord], config: GeneratorConfig
) -> list[EventRecord]:
    duplicate_count = round(config.record_count * config.duplicate_rate)
    if duplicate_count == 0 or not records:
        return records

    rng = random.Random(config.seed + 1)
    duplicates = [replace(rng.choice(records)) for _ in range(duplicate_count)]
    return [*records, *duplicates]


def generate_offline_records(config: GeneratorConfig) -> list[EventRecord]:
    return _append_duplicates(_base_records(config, streaming=False), config)


def generate_stream_records(config: GeneratorConfig) -> list[EventRecord]:
    records = _append_duplicates(_base_records(config, streaming=True), config)
    return sorted(
        records,
        key=lambda record: (
            record.ingestion_time,
            record.sequence_number,
            record.event_id,
        ),
    )
