```sql
WITH matches AS (
    SELECT
        q.q_id,
        h.city,
        ROW_NUMBER() OVER (
            PARTITION BY q.q_id
            ORDER BY h.recorded_from DESC, h.valid_from DESC
        ) AS rn
    FROM questions q
    LEFT JOIN address_history h
        ON h.customer_id = q.customer_id
       AND h.valid_from <= q.as_of_valid
       AND q.as_of_valid < h.valid_to
       AND h.recorded_from <= q.as_of_recorded
       AND q.as_of_recorded < h.recorded_to
)
SELECT q_id, city
FROM matches
WHERE rn = 1
ORDER BY q_id;
```

CONFIDENCE: 70
