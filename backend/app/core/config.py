from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # App
    app_name: str = "Wing It API"
    debug: bool = False

    # Database
    database_url: str = "postgresql://wingit:wingit@localhost:5432/wingit"

    # JWT
    secret_key: str = "change-me-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24 * 7  # 7 days

    class Config:
        env_file = ".env"


settings = Settings()
