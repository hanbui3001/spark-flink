# PyFlink Learning Path

> Track dùng PyFlink Table API và Flink SQL, sau đó mở rộng tới event time và state.

## Thuật ngữ cần biết trong Part này

| Thuật ngữ | Hiểu nhanh |
|---|---|
| TableEnvironment | Entry point cho Table API và Flink SQL |
| Dynamic table | Table thay đổi khi stream nhận record mới |
| Operator | Operation trong execution graph |
| Parallel subtask | Một instance song song của operator |
| Changelog | Chuỗi thay đổi insert/update/delete của table |
| Watermark | Tín hiệu event-time progress |

## Canonical slice

1. [PyFlink mental model](01-pyflink-mental-model.md)

## Code liên quan

- `examples/pyflink/offline_profile.py`
- `examples/pyflink/streaming_window.py`

[Shared Foundations](../00-data-engineering-foundations/README.md) · [PySpark](../01-pyspark/README.md)

