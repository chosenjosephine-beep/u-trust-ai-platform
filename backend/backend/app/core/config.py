from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "U-TRUST AI"
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"

    API_V1_PREFIX: str = "/api/v1"

    DATABASE_URL: str = "sqlite:///./u_trust.db"

    AI_ENABLED: bool = False

    SECRET_KEY: str = "CHANGE_THIS_BEFORE_DEPLOYMENT"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
