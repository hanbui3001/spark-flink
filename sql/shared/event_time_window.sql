-- Event time là timestamp thuộc event, không phải thời điểm engine xử lý record.
-- Cú pháp window cụ thể được điều chỉnh theo Spark SQL hoặc Flink SQL.
SELECT
    window_start,
    window_end,
    category,
    COUNT(*) AS record_count,
    SUM(value) AS value_sum
FROM neutral_events_windowed
GROUP BY window_start, window_end, category;
