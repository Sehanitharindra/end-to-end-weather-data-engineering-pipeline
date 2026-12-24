SELECT
    DATE(created_at) AS day,
    AVG(temperature_c) AS average_temperature,
    AVG(humidity_percent) AS average_humidity,
    AVG(wind_speed_kmh) AS average_wind_speed,
    COUNT(*) AS total_measurements
FROM {{ ref('stg_weather') }}
GROUP BY DATE(created_at)
ORDER BY day