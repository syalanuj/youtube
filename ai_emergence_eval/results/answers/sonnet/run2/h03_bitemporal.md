```sql
SELECT q.q_id, m.city
FROM questions q
LEFT JOIN (
  SELECT q2.q_id, a.city,
         ROW_NUMBER() OVER (PARTITION BY q2.q_id ORDER BY a.recorded_from DESC, a.valid_from DESC) AS rn
  FROM questions q2
  JOIN address_history a
    ON a.customer_id = q2.customer_id
   AND a.valid_from <= q2.as_of_valid
   AND q2.as_of_valid < COALESCE(a.valid_to, DATE '9999-12-31')
   AND a.recorded_from <= q2.as_of_recorded
   AND q2.as_of_recorded < COALESCE(a.recorded_to, TIMESTAMP '9999-12-31 00:00:00')
) m ON m.q_id = q.q_id AND m.rn = 1
ORDER BY q.q_id
```
CONFIDENCE: 90
