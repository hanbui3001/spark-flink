# Shared Data Engineering Foundations

> Phần nền tảng chung trước khi học PySpark hoặc PyFlink.

## Mục tiêu

Sau phần này, người đọc có thể giải thích vì sao dữ liệu được chia thành
partition, vì sao shuffle tốn chi phí, và time semantics ảnh hưởng kết quả
streaming như thế nào.

## Thuật ngữ cần biết trong Part này

| Thuật ngữ | Hiểu nhanh |
|---|---|
| Distributed processing | Xử lý dữ liệu bằng nhiều đơn vị thực thi phối hợp |
| Partition | Một phần dữ liệu có thể được xử lý độc lập |
| Parallelism | Mức độ nhiều công việc có thể chạy đồng thời |
| Cardinality | Số giá trị phân biệt của một field hoặc key |
| Skew | Phân bố dữ liệu không đều |
| Watermark | Ước lượng tiến độ event time của stream |

## Lộ trình canonical slice

1. [Distributed data processing](01-distributed-data-processing.md)
2. [Partition, parallelism, cardinality và skew](02-partition-parallelism-cardinality-skew.md)
3. [Batch, streaming, time và watermark](03-batch-streaming-time-watermark.md)

## Học tiếp

- [PySpark Learning Path](../01-pyspark/README.md)
- [PyFlink Learning Path](../02-pyflink/README.md)

