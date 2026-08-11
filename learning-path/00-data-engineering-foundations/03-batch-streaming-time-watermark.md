# 3. Batch, streaming, time và watermark

> **Tóm tắt một câu:** Streaming correctness phụ thuộc cách pipeline hiểu thời
> gian, thứ tự event và thời điểm coi kết quả window đủ ổn định để phát ra.

> **Loại:** Explanation · **Cấp độ:** Beginner · **Thời gian:** Khoảng 30 phút

[← 2. Partition và skew](02-partition-parallelism-cardinality-skew.md) · [Mục lục Foundations](README.md)

## Thuật ngữ cần biết

| Thuật ngữ | Hiểu nhanh | Nghĩa chính xác |
|---|---|---|
| Bounded data | Input có điểm kết thúc | Engine có thể biết khi đã đọc hết input |
| Unbounded data | Input tiếp tục xuất hiện | Pipeline không giả định điểm kết thúc |
| Event time | Thời điểm event xảy ra | Timestamp thuộc bản thân record/event |
| Processing time | Thời điểm engine xử lý | Clock tại execution environment |
| Watermark | Ước lượng tiến độ event time | Tín hiệu cho biết event cũ hơn ngưỡng ít có khả năng còn đến |
| Late event | Event đến sau progress threshold | Không đồng nghĩa với out-of-order event |

## 1. Batch và streaming

Batch thường xử lý bounded data như một tập file đã tồn tại. Streaming xử lý
unbounded data hoặc input được mô hình hóa như một luồng tiếp tục thay đổi.

Micro-batch gom event thành các batch nhỏ. Streaming-first engine có thể mô hình
hóa operation như graph chạy liên tục. Hai cách đều phải giải quyết state, time
và failure; khác biệt nằm ở execution model và output semantics.

## 2. Ba loại time

- `event_time`: thời điểm event được tạo tại source.
- `ingestion_time`: thời điểm event đi vào boundary của pipeline.
- `processing_time`: thời điểm operator thực sự xử lý event.

Nếu hệ thống chậm hoặc network delay, ba timestamp có thể khác nhau đáng kể.

## 3. Out-of-order và late

Event B có event time sau A nhưng đến pipeline trước A là out-of-order. A chỉ
được gọi là late khi nó đến sau ngưỡng progress mà pipeline đang sử dụng cho
window hoặc state cleanup.

## 4. Watermark

Watermark không nói rằng chắc chắn không còn event cũ. Nó là một progress
estimate giúp engine quyết định khi nào phát kết quả, dọn state hoặc áp dụng
late-data policy.

```text
max observed event time: 10:10
watermark delay:          2 minutes
estimated watermark:     10:08
```

Event có event time `10:07` đến sau thời điểm này có thể được xem là late tùy
semantics của engine và operation.

## 5. Generator streaming

```powershell
$env:PYTHONPATH = "src"
python -m data_lab.cli streaming `
  --output datasets/generated/streaming.jsonl `
  --records 200 `
  --late-event-rate 0.15 `
  --burst-multiplier 5
```

Generator không sleep theo thời gian thật. Nó tạo timestamp cho phép lab tái lập
burst-shaped và late-rate distribution nhanh chóng. Đây không phải bằng chứng
engine đã gặp backpressure; backpressure cần một source phát dữ liệu theo thời
gian và metric runtime của engine.

## 6. Quan niệm dễ gây hiểu nhầm

### “Out-of-order event luôn là late event.”

Sai. Event có thể đến sai thứ tự nhưng vẫn nằm trong lateness mà pipeline chấp
nhận.

### “Watermark là thời gian chờ cố định.”

Chưa chính xác. Nó là tín hiệu event-time progress; cách tạo và propagation phụ
thuộc source, partition và engine.

## 7. Tự kiểm tra

1. Event time khác processing time thế nào?
2. Vì sao watermark không bảo đảm tuyệt đối rằng không còn event cũ?
3. Burst rate và late rate mô tả hai vấn đề khác nhau nào?

## 8. Tóm tắt

Batch/streaming không chỉ khác cách input đến. Với streaming, time semantics,
watermark, late data và state retention là một phần của correctness.

[← 2. Partition và skew](02-partition-parallelism-cardinality-skew.md) · [Mục lục Foundations](README.md)
