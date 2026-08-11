# 1. PySpark mental model

> **Tóm tắt một câu:** PySpark DataFrame code trong Python xây logical plan;
> Spark thực thi distributed tasks khi action yêu cầu kết quả.

> **Loại:** Explanation · **Cấp độ:** Beginner · **Thời gian:** Khoảng 30 phút<br>
> **Target version:** PySpark 4.2.0 · **Nguồn chính:** [Spark documentation](https://spark.apache.org/docs/4.2.0/)

[Mục lục PySpark](README.md)

## Thuật ngữ cần biết

| Thuật ngữ | Hiểu nhanh | Scope |
|---|---|---|
| Driver | Process điều phối application | Application |
| Executor | Process thực thi task và giữ dữ liệu/cache | Worker side |
| Transformation | Operation tạo DataFrame/plan mới | Logical plan |
| Action | Operation yêu cầu kết quả | Kích hoạt execution |
| Job | Execution do action tạo | Application execution |
| Stage | Phase giữa các shuffle boundary | Job |
| Task | Công việc trên một partition | Stage |

## 1. SparkSession

`SparkSession` là entry point cho DataFrame, SQL và catalog operation. Nó không
phải dataset và cũng không phải executor.

## 2. DataFrame không nằm trong Python list

Một DataFrame biểu diễn schema và logical operations trên distributed data. Biến
Python giữ reference tới plan, không chứa toàn bộ record trong process Python.

## 3. Lazy evaluation

```python
filtered = frame.filter("status = 'valid'")
grouped = filtered.groupBy("category").count()
```

Hai dòng trên chủ yếu xây plan. Action như `show`, `count`, `collect` hoặc write
yêu cầu Spark tối ưu và thực thi plan.

## 4. Job, stage và task

```text
Action
-> Job
-> Stages separated by shuffle
-> Tasks processing partitions
```

Task không phải thread Python do người học tự tạo. Spark scheduler quyết định
task dựa trên physical plan và partition.

## 5. Python boundary

Built-in DataFrame expressions được mô tả cho Spark engine. Python UDF có thể
tạo serialization/execution boundary khác, vì vậy không nên dùng UDF khi built-in
function đã biểu diễn được operation.

## 6. Quan sát

Chạy `examples/pyspark/offline_profile.py` sau khi cài optional Spark dependency.
Ví dụ in row count, entity cardinality, duplicate count, key frequency và
formatted physical plan.

## 7. Quan niệm dễ gây hiểu nhầm

### “Transformation chạy ngay khi gọi method.”

Không đúng trong DataFrame API thông thường. Transformation xây plan; action mới
kích hoạt execution.

### “Mỗi DataFrame là một bản sao dữ liệu mới.”

Không đúng. DataFrame mới thường biểu diễn plan mới. Việc materialize, cache hoặc
write là quyết định riêng.

## 8. Tự kiểm tra

1. Driver khác executor thế nào?
2. Transformation khác action thế nào?
3. Shuffle boundary ảnh hưởng stage ra sao?

## 9. Tóm tắt

Đọc PySpark code theo hai lớp: logical operations được khai báo trong Python và
distributed execution được Spark tạo từ physical plan.

## Tài liệu tham khảo

- Apache Spark, [PySpark API](https://spark.apache.org/docs/4.2.0/api/python/)
- Apache Spark, [Spark SQL, DataFrames and Datasets](https://spark.apache.org/docs/4.2.0/sql-programming-guide.html)
- Apache Spark, [Structured Streaming](https://spark.apache.org/docs/4.2.0/streaming/index.html)

[Mục lục PySpark](README.md)
