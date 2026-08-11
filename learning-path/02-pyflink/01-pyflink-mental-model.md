# 1. PyFlink mental model

> **Tóm tắt một câu:** PyFlink Table API và SQL mô tả relational operations;
> Flink chuyển chúng thành operator graph có parallel subtasks xử lý bounded hoặc
> unbounded data.

> **Loại:** Explanation · **Cấp độ:** Beginner · **Thời gian:** Khoảng 30 phút<br>
> **Target version:** PyFlink 2.3.0 · **Nguồn chính:** [Flink documentation](https://nightlies.apache.org/flink/flink-docs-release-2.3/)

[Mục lục PyFlink](README.md)

## Thuật ngữ cần biết

| Thuật ngữ | Hiểu nhanh | Scope |
|---|---|---|
| Bounded | Input có điểm kết thúc | Source/table input |
| Unbounded | Input tiếp tục thay đổi | Streaming source |
| Operator | Operation trong graph | Job graph |
| Task | Runtime execution unit | Operator execution |
| Subtask | Một parallel instance của task/operator | Parallelism slot |
| Dynamic table | Table thay đổi theo stream | Table/SQL abstraction |

## 1. Streaming-first mental model

Flink có thể xem bounded processing như một trường hợp có điểm kết thúc của data
flow. Điều này không có nghĩa mọi job đều unbounded hoặc Flink không xử lý batch.

## 2. TableEnvironment

`TableEnvironment` là entry point để đăng ký table, chạy SQL và tạo Table API
pipeline. Nó giữ catalog/configuration context, không phải bản thân dataset.

## 3. Dynamic table

Với unbounded input, query result có thể thay đổi theo thời gian. Dynamic table
biểu diễn kết quả logic hiện tại; changelog mô tả record nào được insert, update
hoặc delete để chuyển từ trạng thái cũ sang trạng thái mới.

## 4. Operator, task và subtask

```text
Table API / SQL
-> optimized plan
-> operators
-> parallel subtasks
-> records and state
```

Parallelism quyết định số subtask của operator. Partitioning quyết định record
được chuyển tới subtask nào.

## 5. Python boundary

Built-in Table API expression và SQL cho phép planner hiểu operation. Python
function tùy chỉnh có thể tạo boundary và hạn chế optimization, nên chỉ dùng khi
built-in expression không biểu diễn được logic.

## 6. Quan sát

`examples/pyflink/offline_profile.py` tạo bounded table từ JSONL và group theo
`entity_id`. `streaming_window.py` khai báo event-time watermark và tumbling
window trên cùng neutral schema. Filesystem input hiện là bounded replay để học
time semantics; nó chưa phải lab backpressure hoặc continuous source.

## 7. Quan niệm dễ gây hiểu nhầm

### “Streaming-first nghĩa Flink không xử lý batch.”

Sai. Flink có batch execution cho bounded data; streaming-first mô tả nền tảng
dataflow và khả năng mô hình hóa unbounded processing.

### “Dynamic table là một table được ghi lại toàn bộ sau mỗi event.”

Không đúng. Đây là logical abstraction; changelog cho phép biểu diễn thay đổi mà
không nhất thiết materialize toàn bộ table sau từng record.

## 8. Tự kiểm tra

1. Operator khác subtask thế nào?
2. Dynamic table cần changelog để biểu diễn điều gì?
3. Partitioning ảnh hưởng record routing ra sao?

## 9. Tóm tắt

Đọc PyFlink theo ba lớp: relational operation, optimized operator graph và
parallel runtime subtasks xử lý record/state.

## Tài liệu tham khảo

- Apache Flink, [Python API](https://nightlies.apache.org/flink/flink-docs-release-2.3/docs/dev/python/overview/)
- Apache Flink, [Table API and SQL](https://nightlies.apache.org/flink/flink-docs-release-2.3/docs/dev/table/overview/)
- Apache Flink, [Timely stream processing](https://nightlies.apache.org/flink/flink-docs-release-2.3/docs/concepts/time/)

[Mục lục PyFlink](README.md)
