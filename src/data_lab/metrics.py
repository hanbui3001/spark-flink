from collections import Counter
from dataclasses import dataclass
from typing import Callable, Iterable, TypeVar


T = TypeVar("T")


@dataclass(frozen=True)
class DistributionReport:
    counts: dict[str, int]
    hot_key: str | None
    min_count: int
    max_count: int
    average_count: float


def key_distribution(
    records: Iterable[T], key: Callable[[T], str]
) -> DistributionReport:
    counts = Counter(key(record) for record in records)
    if not counts:
        return DistributionReport({}, None, 0, 0, 0.0)

    hot_key, max_count = counts.most_common(1)[0]
    values = list(counts.values())
    return DistributionReport(
        counts=dict(counts),
        hot_key=hot_key,
        min_count=min(values),
        max_count=max_count,
        average_count=sum(values) / len(values),
    )


def cardinality_report(
    records: Iterable[T], fields: dict[str, Callable[[T], object]]
) -> dict[str, int]:
    materialized = list(records)
    return {
        name: len({extractor(record) for record in materialized})
        for name, extractor in fields.items()
    }
