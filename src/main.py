from .extract import extract_weather_data
from .transform import transform_weather_data
from .load import load_weather_data
from .logger import logger


def main():

    logger.info("Pipeline started")

    # -------------------
    # 1. Extract
    # -------------------
    logger.info("Extracting weather data...")
    weather_json = extract_weather_data()

    if weather_json is None:
        logger.info("Extraction failed. Stopping pipeline.")
        return

    # -------------------
    # 2. Transform
    # -------------------
    logger.info("Transforming data...")
    weather_df = transform_weather_data(weather_json)

    if weather_df is None:
        logger.error("Pipeline stopped during transformation.")
        return

    # print(weather_df)

    #load_weather_data(validated_df)
    
    # -------------------
    # 3. Load
    # -------------------
    logger.info("Loading data into PostgreSQL...")
    load_weather_data(weather_df)
    

    logger.info("Pipeline completed successfully!")


if __name__ == "__main__":
    main()
