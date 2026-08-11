# 2. Partition, parallelism, cardinality và skew

> **Tóm tắt một câu:** Partition mô tả cách dữ liệu được chia, parallelism mô tả
> mức execution đồng thời, còn cardinality và skew quyết định mức độ cân bằng.

> **Loại:** Explanation · **Cấp độ:** Beginner · **Thời gian:** Khoảng 30 phút

[← 1. Distributed processing](01-distributed-data-processing.md) · [Mục lục Foundations](README.md) · [3. Batch và streaming →](03-batch-streaming-time-watermark.md)

## Thuật ngữ cần biết

| Thuật ngữ | Hiểu nhanh | Dễ nhầm với |
|---|---|---|
| Partition | Một phần dữ liệu | Parallelism |
| Parallelism | Số execution unit có thể chạy đồng thời | Partition count |
| Cardinality | Số giá trị distinct | Tổng số record |
| Distribution | Cách record phân bố theo key | Cardinality |
| Skew | Một số key/partition lớn vượt trội | High cardinality |
| Hot key | Key có tần suất rất cao | Key quan trọng về business |

## 1. Partition khác parallelism

Một dataset có thể có 100 partition nhưng môi trường chỉ chạy 8 task đồng thời.
Các partition còn lại chờ lượt. Ngược lại, tăng parallelism không tạo thêm dữ
liệu nếu dataset chỉ có một partition có thể đọc.

## 2. Cardinality khác data volume

Một triệu record có thể chỉ có hai `status`, nên cardinality của `status` là 2.
Một triệu record cũng có thể có gần một triệu `event_id` khác nhau. Data volume
giống nhau nhưng memory và state behavior rất khác.

## 3. Skewed distribution

```text
Uniform:  key-a=25, key-b=24, key-c=26, key-d=25
Skewed:   key-a=91, key-b=3,  key-c=4,  key-d=2
```

Nếu partitioning dùng key, `key-a` có thể tạo một partition lớn và task xử lý nó
trở thành straggler — task chậm hơn đáng kể so với phần còn lại.

## 4. Quan sát bằng generator

```powershell
$env:PYTHONPATH = "src"
python -m data_lab.cli offline `
  --output datasets/generated/skewed.jsonl `
  --records 1000 `
  --key-cardinality 20 `
  --skew-factor 0.8
```

`skew-factor 0.8` làm phần lớn record dùng `entity-000`. Đây là dữ liệu học tập
có chủ đích, không phải mô phỏng một business domain.

## 5. Evidence cần thu thập

- Record count theo key.
- Distinct key count.
- Min/max/average record count theo key hoặc partition.
- Tỉ lệ record của hot key.
- Thời gian của task chậm nhất so với median task.

## 6. Quan niệm dễ gây hiểu nhầm

### “High cardinality chính là skew.”

Sai. High cardinality nghĩa có nhiều key distinct. Skew nghĩa phân bố tần suất
không đều. Dataset có thể high-cardinality nhưng vẫn phân bố gần đều.

### “Tăng partition luôn sửa được hot key.”

Không chắc. Nếu cùng một key phải về cùng partition để bảo đảm correctness, một
hot key vẫn có thể tập trung vào một task.

## 7. Tự kiểm tra

1. 100 partition và parallelism 8 tạo execution như thế nào?
2. Vì sao `event_id` thường high-cardinality?
3. Metric nào chứng minh dataset bị skew?

## 8. Tóm tắt

Đừng tối ưu chỉ dựa trên tổng số record. Hãy đo cardinality, frequency
distribution và partition size để thấy nơi công việc thực sự mất cân bằng.

[← 1. Distributed processing](01-distributed-data-processing.md) · [Mục lục Foundations](README.md) · [3. Batch và streaming →](03-batch-streaming-time-watermark.md)

