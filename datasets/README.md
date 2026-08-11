# Datasets

`datasets/generated/` chứa JSONL do `data_lab.cli` tạo và không được commit theo
`.gitignore`.

Schema trung tính:

| Field | Vai trò học tập |
|---|---|
| `event_id` | Duplicate identity |
| `entity_id` | Partition, cardinality, skew và state key |
| `event_time` | Event-time window và late data |
| `ingestion_time` | Đo delay và lateness |
| `category`, `region`, `status` | Low/medium-cardinality dimensions |
| `value` | Aggregation measure |
| `sequence_number` | Order và replay |
| `schema_version` | Schema evolution |
| `attributes` | Nested/open-ended data |
