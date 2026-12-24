import pandas as pd
from .extract import extract_weather_data
from .logger import logger


def transform_weather_data(weather_json):

    try:
        
        # current = weather_json["current"]
        hourly = weather_json["hourly"]

        df = pd.DataFrame(hourly)

        df.rename(columns={
            "time": "timestamp",
            "temperature_2m": "temperature_c",
            "relative_humidity_2m": "humidity_percent",
            "wind_speed_10m": "wind_speed_kmh"
        }, inplace=True)

        df["city"] = "Oulu"

        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df["date"] = df["timestamp"].dt.date
        df["time"] = df["timestamp"].dt.time

        df.dropna(inplace=True)

        df = df.astype({
            "temperature_c": float,
            "humidity_percent": int,
            "wind_speed_kmh": float
        })

        

        if df.empty:
            logger.warning("DataFrame is empty after cleaning.")
            return None

        logger.info("Transformation completed.")

        return df
    
    except KeyError as e:
        logger.error(f"Missing JSON key: {e}")

    except Exception as e:
        logger.error(f"Transformation failed: {e}")

    return None


if __name__ == "__main__":

    weather_json = extract_weather_data()
    # print("Data extraction completed")
    weather_df = transform_weather_data(weather_json)
    # print("Transformation completed")
    logger.info("Transformation completed")

    # print(weather_df)

    weather_df.to_csv("data/weather.csv", index=False)

    logger.info("Data saved to weather.csv")
