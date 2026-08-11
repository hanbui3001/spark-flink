# Engine Versions

| Component | Target version | Trạng thái hiện tại |
|---|---:|---|
| Python | 3.11+ | Code nền đã chạy bằng Python 3.12 |
| PySpark | 4.2.0 | Đã pin dependency; chưa cài/chạy engine job |
| Apache Flink/PyFlink | 2.3.0 | Đã pin dependency; chưa cài/chạy engine job |
| Java runtime | Theo yêu cầu của engine release | Không phải nội dung learner-facing |

Không tuyên bố engine examples đã được runtime-verified cho tới khi optional
dependencies được cài và các job được chạy thành công trên phiên bản đã pin.

## Nguồn

- Apache Spark 4.2.0: <https://spark.apache.org/docs/4.2.0/>
- PySpark API: <https://spark.apache.org/docs/4.2.0/api/python/>
- Apache Flink 2.3: <https://nightlies.apache.org/flink/flink-docs-release-2.3/>
- PyFlink: <https://nightlies.apache.org/flink/flink-docs-release-2.3/docs/dev/python/overview/>
