from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True)
class EventRecord:
    event_id: str
    entity_id: str
    event_time: str
    ingestion_time: str
    category: str
    region: str
    value: float
    status: str
    sequence_number: int
    schema_version: int
    attributes: dict[str, str] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

