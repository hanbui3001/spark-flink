# Terminology Registry

> Cách dùng thuật ngữ thống nhất trong toàn bộ tài liệu.

| English term | Cách dùng | Giải thích ngắn | Không đồng nhất với |
|---|---|---|---|
| Batch | Batch | Xử lý bounded input | Một file duy nhất |
| Bounded data | Bounded data | Input có điểm kết thúc | Batch size |
| Cardinality | Cardinality | Số giá trị distinct | Record count |
| Checkpoint | Checkpoint | Snapshot phục vụ recovery | Cache |
| DataFrame | DataFrame | Distributed table có schema trong Spark | Python dataframe local |
| Dynamic table | Dynamic table | Table logic thay đổi theo stream | File table tĩnh |
| Event time | Event time | Thời điểm thuộc event | Processing time |
| Hot key | Hot key | Key có frequency rất cao | Business key quan trọng |
| Ingestion time | Ingestion time | Thời điểm pipeline nhận event | Event time |
| Job | Job | Phải ghi rõ Spark hay Flink context | Cùng một object ở hai engine |
| Late event | Late event | Event đến sau progress threshold | Mọi out-of-order event |
| Operator | Operator | Operation trong dataflow | Python operator |
| Parallelism | Parallelism | Mức execution đồng thời | Partition count |
| Partition | Partition | Phần dữ liệu hoặc routing unit theo context | Worker |
| Processing time | Processing time | Clock lúc engine xử lý | Event time |
| Schema | Schema | Tên field, type, nullability và structure | Một sample record |
| Shuffle | Shuffle | Phân phối lại dữ liệu | Mọi transformation |
| Skew | Skew | Phân bố không đều | High cardinality |
| State | State | Dữ liệu giữ qua nhiều record/operation | Output file |
| Streaming | Streaming | Xử lý unbounded/changing input | Real-time tuyệt đối |
| Subtask | Subtask | Parallel runtime instance trong Flink | Worker process |
| Table API | Table API | Relational API của Flink | SQL text thuần túy |
| Task | Task | Ghi rõ engine context | Worker process |
| Watermark | Watermark | Ước lượng event-time progress | Fixed sleep time |
| Window | Window | Nhóm record theo time/rule | UI window |
