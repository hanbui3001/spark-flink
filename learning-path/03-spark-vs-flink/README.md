# Spark vs Flink Comparison Labs

> So sánh hai engine bằng cùng neutral dataset, requirement và verification
> criteria; không tìm một công nghệ thắng tuyệt đối.

## Thuật ngữ cần biết

| Thuật ngữ | Spark | Flink |
|---|---|---|
| Job | Execution được action kích hoạt | Dataflow application được submit/executed |
| Stage | Phase bị chia bởi shuffle boundary | Không ánh xạ trực tiếp sang cùng khái niệm |
| Task | Xử lý một partition trong stage | Runtime execution của operator/subtask |
| Table | DataFrame/Spark SQL abstraction | Dynamic/bounded Table abstraction |
| Streaming | Structured Streaming, thường micro-batch | Streaming-first dataflow |

## Nguyên tắc lab

Mỗi lab dùng:

- Cùng schema và input JSONL.
- Cùng expected output hoặc invariant.
- Cùng data-quality metrics.
- Execution evidence riêng của từng engine.
- Phần giải thích nơi mental model không thể ánh xạ một-một.

## Canonical comparison

1. Offline profile: count, cardinality, duplicate và key distribution.
2. Event-time window: watermark, window aggregate và late-event policy.
3. Skew: hot key và execution imbalance.
4. Burst-shaped replay: ingestion timestamp distribution. Backpressure runtime là
   lab sau và cần source phát dữ liệu theo thời gian thực.

## Điều không làm

- Không benchmark trên laptop rồi kết luận engine nào nhanh hơn.
- Không dịch nguyên Spark term thành Flink term.
- Không so sánh API chỉ bằng số dòng code.
- Không bỏ qua output semantics và correctness boundary.

[Shared Foundations](../00-data-engineering-foundations/README.md) · [PySpark](../01-pyspark/README.md) · [PyFlink](../02-pyflink/README.md)
