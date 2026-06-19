from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    poll_interval: int = 2

settings = Settings()