from sqlalchemy import create_engine
from .transform import transform_weather_data
from .extract import extract_weather_data
from .config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD
)
from .logger import logger


def load_weather_data(df):

    try:
        """
        Load weather DataFrame into PostgreSQL.
        """
        engine = create_engine(
        f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        )


        # Load DataFrame into PostgreSQL
        df.to_sql(
            name="weather_data",
            con=engine,
            if_exists="append",   # append new rows
            index=False
        )

        logger.info("Weather data loaded successfully!")
        
    except Exception as e:
        logger.error(f"Database error: {e}")

if __name__ == "__main__":

    # Extract
    weather_json = extract_weather_data()

    # Transform
    weather_df = transform_weather_data(weather_json)

    # Load
    load_weather_data(weather_df)
