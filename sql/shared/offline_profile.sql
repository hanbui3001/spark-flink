-- Cardinality là số giá trị phân biệt của một column.
-- Tần suất theo entity_id giúp quan sát hot key và skewed distribution.
SELECT
    entity_id,
    COUNT(*) AS record_count
FROM neutral_events
GROUP BY entity_id
ORDER BY record_count DESC;

-- event_id xuất hiện nhiều hơn một lần là ứng viên duplicate.
SELECT
    event_id,
    COUNT(*) AS occurrence_count
FROM neutral_events
GROUP BY event_id
HAVING COUNT(*) > 1;

