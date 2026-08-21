from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "GardenVIA API"
    app_version: str = "0.1.0"

    database_url: str = (
        "postgresql://gardenvia:gardenvia_dev@db:5432/gardenvia"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()