# 1. Distributed data processing

> **Tóm tắt một câu:** Distributed data processing chia dữ liệu và computation
> cho nhiều đơn vị thực thi, đổi lại hệ thống phải trả chi phí coordination,
> communication và fault handling.

> **Loại:** Explanation · **Cấp độ:** Beginner · **Thời gian:** Khoảng 20 phút

[Mục lục Foundations](README.md) · [2. Partition và skew →](02-partition-parallelism-cardinality-skew.md)

## Thuật ngữ cần biết

| Thuật ngữ | Hiểu nhanh | Nghĩa trong chapter |
|---|---|---|
| Distributed | Phân tán | Công việc chạy trên nhiều execution unit có coordination |
| Worker | Đơn vị thực thi | Process hoặc machine nhận task xử lý dữ liệu |
| Task | Phần công việc | Execution unit áp dụng operation lên một phần input |
| Coordination | Phối hợp | Trao đổi metadata, tiến độ và trạng thái giữa các thành phần |
| Fault tolerance | Chịu lỗi | Khả năng tiếp tục hoặc khôi phục khi một phần execution thất bại |

## 1. Vấn đề cần giải quyết

Một process bị giới hạn bởi CPU, memory, disk throughput và thời gian. Khi dữ
liệu hoặc computation vượt giới hạn đó, hệ thống cần chia input thành nhiều phần
và xử lý chúng bằng nhiều task.

## 2. Hiểu nhanh

Hãy xem dataset như một tập record có thể chia thành nhiều nhóm. Mỗi worker xử
lý một hoặc nhiều nhóm. Kết quả cuối chỉ đúng khi các worker hiểu cùng schema,
operation và cách kết hợp output.

## 3. Mô hình chính xác

```text
Dataset
-> partitions
-> tasks
-> workers
-> partial results
-> combined result
```

Distributed processing không chỉ là “chạy nhiều function cùng lúc”. Nó còn có:

- Serialization khi dữ liệu đi qua process boundary.
- Network transfer khi dữ liệu đổi worker.
- Coordination để phân công task và theo dõi trạng thái.
- Retry hoặc recovery khi task thất bại.

## 4. Ví dụ dữ liệu trung tính

Generator trong project tạo record có `entity_id`, `event_id`, `event_time` và
`value`. Một aggregation theo `entity_id` có thể xử lý từng partition trước,
nhưng các record cùng key phải được đưa về cùng nơi để kết hợp đúng.

## 5. Điều cần quan sát

- Số partition đầu vào.
- Số task thực sự chạy.
- Số record mỗi partition.
- Dữ liệu có di chuyển giữa execution unit hay không.
- Task nào chạy lâu hơn phần còn lại.

## 6. Quan niệm dễ gây hiểu nhầm

### “Distributed luôn nhanh hơn local.”

Không đúng. Với dataset nhỏ, serialization, startup và coordination có thể tốn
nhiều thời gian hơn computation.

### “Nhiều worker tự động làm mọi operation song song.”

Không đúng. Parallelism còn phụ thuộc partition count, dependency giữa operation
và data distribution.

## 7. Tự kiểm tra

1. Task khác worker như thế nào?
2. Vì sao một aggregation theo key có thể cần network transfer?
3. Distributed processing tạo thêm failure mode nào so với một process local?

## 8. Tóm tắt

Distributed processing chia dữ liệu và computation để vượt giới hạn một execution
unit. Lợi ích scale đi cùng chi phí data movement, coordination và recovery.

[Mục lục Foundations](README.md) · [2. Partition và skew →](02-partition-parallelism-cardinality-skew.md)

