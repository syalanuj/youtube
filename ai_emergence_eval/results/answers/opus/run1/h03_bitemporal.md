```sql
SELECT q.q_id, a.city
FROM questions q
LEFT JOIN address_history a
  ON a.customer_id = q.customer_id
 AND (a.valid_from IS NULL OR a.valid_from <= q.as_of_valid)
 AND (a.valid_to IS NULL OR q.as_of_valid < a.valid_to)
 AND (a.recorded_from IS NULL OR a.recorded_from <= q.as_of_recorded)
 AND (a.recorded_to IS NULL OR q.as_of_recorded < a.recorded_to)
QUALIFY ROW_NUMBER() OVER (PARTITION BY q.q_id
                           ORDER BY a.recorded_from DESC NULLS LAST,
                                    a.valid_from DESC NULLS LAST) = 1
ORDER BY q.q_id
```
CONFIDENCE: 85
