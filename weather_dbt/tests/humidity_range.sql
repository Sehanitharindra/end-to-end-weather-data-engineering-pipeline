SELECT *
FROM {{ ref('stg_weather') }}
WHERE humidity_percent < 0
   OR humidity_percent > 100