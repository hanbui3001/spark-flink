# Data Engineering, Spark và Flink Glossary

## Batch

Xử lý một tập input có giới hạn. Batch không yêu cầu input chỉ nằm trong một file.

## Bounded data

Input có điểm kết thúc mà engine có thể hoàn thành việc đọc.

## Cardinality

Số giá trị phân biệt của field hoặc key. Cardinality không phải tổng record count.

## Checkpoint

Snapshot trạng thái và progress dùng cho recovery. Checkpoint không đồng nghĩa
với cache kết quả để tăng tốc truy vấn.

## DataFrame

Trong Spark, distributed table có schema và logical plan. Nó không phải toàn bộ
dữ liệu nằm trong Python process.

## Dynamic table

Trong Flink Table/SQL, table logic thay đổi khi stream nhận thêm record. Changelog
biểu diễn các thay đổi của table.

## Event time

Timestamp mô tả khi event xảy ra tại source hoặc domain tạo event.

## Fault tolerance

Khả năng tiếp tục hoặc khôi phục computation khi một phần execution thất bại.

## Hot key

Key có số record cao vượt trội, thường tạo partition hoặc state imbalance.

## Ingestion time

Thời điểm event đi vào một boundary của pipeline. Nó có thể khác event time.

## Job

Đơn vị execution cấp cao. Spark và Flink dùng từ này với lifecycle/scope không
hoàn toàn giống nhau; luôn đọc theo engine context.

## Late event

Event đến sau progress threshold dùng bởi window/state operation. Event đến sai
thứ tự chưa chắc đã late.

## Operator

Operation trong execution graph, ví dụ filter, aggregate hoặc window.

## Parallelism

Số execution instance có thể chạy đồng thời cho một phần dataflow.

## Partition

Một phần dữ liệu có thể được xử lý hoặc routed độc lập. Partition không phải
worker và không luôn bằng số task chạy đồng thời.

## Processing time

Thời điểm clock của engine khi record được xử lý.

## Schema

Contract mô tả field, data type, nullability và nested structure của record.

## Schema evolution

Sự thay đổi schema qua version, như thêm field, đổi type hoặc rename field.

## Shuffle

Data movement phân phối lại record để đáp ứng grouping, join hoặc partitioning
requirement mới.

## Skew

Phân bố dữ liệu không đều khiến một số key, partition hoặc task lớn hơn phần còn
lại. Skew khác high cardinality.

## State

Dữ liệu operator giữ giữa nhiều record, ví dụ aggregate theo key hoặc dedup set.

## Streaming

Xử lý input tiếp tục xuất hiện hoặc table liên tục thay đổi. Streaming không bảo
đảm latency bằng không.

## Subtask

Trong Flink, một parallel runtime instance của task/operator.

## Table API

Relational API của Flink để khai báo operation trên Table bằng expression.

## Task

Đơn vị công việc runtime. Nghĩa chi tiết phải được đọc theo Spark hoặc Flink.

## Watermark

Ước lượng tiến độ event time giúp engine quyết định window/state có thể tiến tới
đâu. Watermark không bảo đảm tuyệt đối rằng event cũ sẽ không còn đến.

## Window

Quy tắc nhóm record theo time hoặc boundary khác để aggregation/state có phạm vi.

## Backpressure

Tín hiệu runtime cho thấy downstream operator xử lý chậm hơn tốc độ upstream gửi
record. Burst-shaped timestamps không tự chứng minh backpressure đã xảy ra.

## Changelog

Chuỗi thay đổi insert, update hoặc delete dùng để biểu diễn dynamic table thay đổi
theo thời gian.

## Throughput

Số record hoặc byte được xử lý trong một đơn vị thời gian. Throughput khác
latency của từng record.
