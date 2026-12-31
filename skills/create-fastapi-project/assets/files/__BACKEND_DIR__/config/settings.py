from pydantic_settings import BaseSettings, SettingsConfigDict
# [imports]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = ""
    test_database_url: str = ""
    debug: bool = False
    db_echo: bool = False
    cors_origins: list[str] = ["http://localhost:8080"]
    # [settings]


settings = Settings()
