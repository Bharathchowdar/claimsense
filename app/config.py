from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    OPENAI_API_KEY: str | None = None
    GEMINI_API_KEY: str | None = None

    MODEL_PROVIDER: str = "simulation"
    MODEL_NAME: str = "gpt-4o-mini"

    TEMPERATURE: float = 0.2
    MAX_TOKENS: int = 2000
    TIMEOUT: int = 30
    MAX_RETRIES: int = 3

    VECTOR_BACKEND: str = "chroma"

    class Config:
        env_file = ".env"


settings = Settings()