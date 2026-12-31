import os

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file ='.env', env_file_encoding='utf-8')
    database_url: str
    fflogs_client_id: str
    fflogs_client_secret: str

setting = Settings() # type: ignore