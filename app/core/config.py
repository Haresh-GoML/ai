from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str
    API_VERSION: str
    DEBUG: bool
    DATABASE_URL: str
    BEDROCK_MODEL_ID : str = ""
    DATABASE_READY : bool = False
    AWS_DEMO_MODE : bool = True
    AWS_REGION : str = ""
    AWS_ACCESS_KEY_ID : str = ""
    AWS_SECRET_ACCESS_KEY : str = ""


    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )



settings = Settings()