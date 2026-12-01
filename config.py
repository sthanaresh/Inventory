from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_path: str
    app_name: str
    low_stock_limit: int

    sender_email: str
    sender_password: str
    owner_email: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()

# Database configuration
DATABASE_PATH = settings.database_path
APP_NAME = settings.app_name

# Inventory configuration
LOW_STOCK_LIMIT = settings.low_stock_limit

# Email configuration
SENDER_EMAIL = settings.sender_email
SENDER_PASSWORD = settings.sender_password
OWNER_EMAIL = settings.owner_email


def get_settings():
    return Settings()
