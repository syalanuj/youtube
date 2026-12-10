```sql
SELECT
    q.q_id,
    MAX(h.city) AS city
FROM questions q
LEFT JOIN address_history h
  ON h.customer_id = q.customer_id
 AND h.valid_from <= q.as_of_valid
 AND q.as_of_valid < h.valid_to
 AND h.recorded_from <= q.as_of_recorded
 AND (h.recorded_to IS NULL OR q.as_of_recorded < h.recorded_to)
GROUP BY q.q_id;
```

CONFIDENCE: 80
