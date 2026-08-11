from dataclasses import dataclass


@dataclass(frozen=True)
class GeneratorConfig:
    seed: int = 42
    record_count: int = 100
    key_cardinality: int = 20
    skew_factor: float = 0.0
    duplicate_rate: float = 0.0
    late_event_rate: float = 0.0
    burst_multiplier: int = 1
