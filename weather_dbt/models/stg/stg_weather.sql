SELECT DISTINCT ON (timestamp)
    timestamp AS created_at,
    temperature_c,
    humidity_percent,
    wind_speed_kmh,
    city
FROM public.weather_data
WHERE timestamp IS NOT NULL
ORDER BY timestamp DESC