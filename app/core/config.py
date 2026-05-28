from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str
    sync_database_url: str
    riot_api_key: str

    model_config = SettingsConfigDict(
        env_file=".env", # Автоматически читает .env
        extra="ignore", # Это же правило будет в Riot DTO models. (Riot API любит добавлять новые поля)
    )


settings = Settings()