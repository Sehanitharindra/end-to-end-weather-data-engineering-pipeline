
{{ config(
    materialized='incremental',
    unique_key='created_at'
) }}

SELECT
    created_at,
    temperature_c,
    {{ to_farenheit('temperature_c', 1) }} AS temperature_f,
    humidity_percent,
    wind_speed_kmh
FROM {{ ref('stg_weather') }}
ORDER BY created_at DESC
