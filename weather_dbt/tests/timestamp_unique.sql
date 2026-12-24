SELECT
    created_at,
    COUNT(*) AS record_count
FROM {{ ref('stg_weather') }}
GROUP BY created_at
HAVING COUNT(*) > 1