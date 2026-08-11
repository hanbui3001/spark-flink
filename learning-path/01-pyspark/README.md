# PySpark Learning Path

> Track dùng PySpark DataFrame và Spark SQL để học batch và Structured Streaming.

## Thuật ngữ cần biết trong Part này

| Thuật ngữ | Hiểu nhanh |
|---|---|
| SparkSession | Entry point để tạo DataFrame và chạy Spark SQL |
| DataFrame | Distributed table có schema |
| Lazy evaluation | Transformation chỉ tạo plan trước khi action yêu cầu execution |
| Job | Execution được kích hoạt bởi action |
| Stage | Nhóm task không bị ngăn cách bởi shuffle boundary |
| Task | Công việc xử lý một partition trong một stage |

## Canonical slice

1. [PySpark mental model](01-pyspark-mental-model.md)

## Code liên quan

- `examples/pyspark/offline_profile.py`
- `examples/pyspark/streaming_window.py`

[Shared Foundations](../00-data-engineering-foundations/README.md) · [PyFlink](../02-pyflink/README.md)

