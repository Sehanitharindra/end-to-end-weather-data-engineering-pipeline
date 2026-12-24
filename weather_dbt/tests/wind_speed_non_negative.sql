SELECT *
FROM {{ ref('stg_weather') }}
WHERE wind_speed_kmh < 0