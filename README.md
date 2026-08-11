# PySpark và PyFlink cho Data Engineer

Bộ tài liệu và code lab local-first dành cho người đã biết Python nhưng mới học
xử lý dữ liệu phân tán.

Phạm vi cốt lõi:

- Shared Data Engineering Foundations.
- PySpark DataFrame và Spark SQL.
- PyFlink Table API và Flink SQL.
- Offline/streaming data problems trên dữ liệu kỹ thuật trung tính.
- So sánh Spark và Flink bằng cùng input và verification criteria.

Project không dùng Java/Scala ở tầng người học và không gắn với backend, web,
e-commerce, Docker hoặc Kubernetes.

## Trạng thái

Canonical slice đang được triển khai. Neutral data generator và metric modules
không yêu cầu cài PySpark/PyFlink; engine examples dùng optional dependencies.

## Bắt đầu đọc

```text
Shared Foundations
        |
   +----+----+
   |         |
PySpark   PyFlink
   +----+----+
        |
 Comparison Labs
```

- [Shared Data Engineering Foundations](learning-path/00-data-engineering-foundations/README.md)
- [PySpark Learning Path](learning-path/01-pyspark/README.md)
- [PyFlink Learning Path](learning-path/02-pyflink/README.md)
- [Spark vs Flink Comparison Labs](learning-path/03-spark-vs-flink/README.md)
- [Glossary](reference/glossary.md)
- [Terminology Registry](reference/terminology-registry.md)

## Chạy code nền local

Tạo virtual environment bằng Python 3.11+:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
$env:PYTHONPATH = "src;."
```

Chạy test tối thiểu:

```powershell
python -m unittest discover -s tests -v
```

Tạo offline dataset có skew và duplicate:

```powershell
python -m data_lab.cli offline `
  --output datasets/generated/offline.jsonl `
  --records 1000 `
  --key-cardinality 20 `
  --skew-factor 0.8 `
  --duplicate-rate 0.1
```

Tạo streaming dataset có late events và burst timestamps:

```powershell
python -m data_lab.cli streaming `
  --output datasets/generated/streaming.jsonl `
  --records 1000 `
  --late-event-rate 0.15 `
  --burst-multiplier 5
```

Streaming generator sắp record theo `ingestion_time`, nên late records xuất hiện
sau các event mới hơn trong file replay. `burst-multiplier` nén khoảng cách
ingestion timestamp để tạo burst-shaped data; nó không tự tạo network pressure
hoặc backpressure runtime.

## Optional engine dependencies

Code nền không cần Spark/Flink. Khi muốn chạy engine examples, tạo virtual
environment Python phù hợp rồi cài optional extra:

```powershell
python -m pip install -e ".[spark]"
python -m pip install -e ".[flink]"
```

Engine runtime chưa được cài hoặc chạy trong canonical scaffold hiện tại, vì vậy
không xem import smoke test là bằng chứng job Spark/Flink đã execution thành công.

Target versions và trạng thái kiểm chứng nằm trong
[Engine Versions](reference/engine-versions.md).

## Cấu trúc chính

```text
src/data_lab/       Neutral generator, dedup và metrics
examples/pyspark/   PySpark local examples
examples/pyflink/   PyFlink local examples
sql/shared/         SQL requirement trung tính
learning-path/      Shared, PySpark, PyFlink và comparison docs
reference/          Glossary và terminology registry
tests/              Standard-library unit tests
```
