```sql
WITH matches AS (
  SELECT q.q_id, a.city,
         ROW_NUMBER() OVER (PARTITION BY q.q_id ORDER BY a.recorded_from DESC, a.valid_from DESC) AS rn
  FROM questions q
  JOIN address_history a
    ON a.customer_id = q.customer_id
   AND a.valid_from <= q.as_of_valid
   AND (a.valid_to IS NULL OR q.as_of_valid < a.valid_to)
   AND a.recorded_from <= q.as_of_recorded
   AND (a.recorded_to IS NULL OR q.as_of_recorded < a.recorded_to)
)
SELECT q.q_id, m.city
FROM questions q
LEFT JOIN matches m
  ON m.q_id = q.q_id AND m.rn = 1
ORDER BY q.q_id
```
CONFIDENCE: 85
