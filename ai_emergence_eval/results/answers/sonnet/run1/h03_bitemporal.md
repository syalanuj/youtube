```sql
SELECT q.q_id, a.city
FROM questions q
LEFT JOIN address_history a
  ON a.customer_id = q.customer_id
 AND a.valid_from <= q.as_of_valid
 AND q.as_of_valid < COALESCE(a.valid_to, DATE '9999-12-31')
 AND a.recorded_from <= q.as_of_recorded
 AND q.as_of_recorded < COALESCE(a.recorded_to, TIMESTAMP '9999-12-31 00:00:00')
QUALIFY ROW_NUMBER() OVER (
  PARTITION BY q.q_id
  ORDER BY a.recorded_from DESC NULLS LAST, a.valid_from DESC NULLS LAST
) = 1
ORDER BY q.q_id
```
CONFIDENCE: 88
