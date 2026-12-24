{%- macro to_farenheit(temperature_celsius, decimal_places = 2) -%}
    ROUND((({{temperature_celsius}} * 9/5)::numeric + 32), {{decimal_places}})
{%- endmacro -%}