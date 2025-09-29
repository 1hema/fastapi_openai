from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

# IMPORTANT: You must export OPENAI_API_KEY in your shell 
# (e.g., export OPENAI_API_KEY='sk-...') before running uvicorn.

class Settings(BaseSettings):
    """
    Application settings loaded from environment variables or .env file.
    """
    # This field is required and will cause a validation error if missing.
    OPENAI_API_KEY: str = Field(..., validation_alias="OPENAI_API_KEY")

    model_config = SettingsConfigDict(
        env_file='.env', 
        env_file_encoding='utf-8',
        extra='ignore' # Ignores extra fields in the environment
    )

settings = Settings()
