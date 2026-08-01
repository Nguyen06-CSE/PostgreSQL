from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str

    # # Dùng riêng cho Alembic (chạy đồng bộ, cần driver psycopg2)
    # @property
    # def SYNC_DATABASE_URL(self) -> str:
    #     return self.DATABASE_URL.replace("postgresql+asyncpg", "postgresql+psycopg2")

    # # --- JWT / Security ---
    # SECRET_KEY: str = "change-me-in-production"
    # ALGORITHM: str = "HS256"
    # ACCESS_TOKEN_EXPIRE_MINUTES: int = 60


    APP_NAME: str = "EduManage"
    DEBUG: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
