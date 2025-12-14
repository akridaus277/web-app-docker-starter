from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Kita bisa kosongkan dulu, atau gunakan untuk setting tambahan
    # db_url: str
    # db_name: str
    # db_collection_name: str

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()