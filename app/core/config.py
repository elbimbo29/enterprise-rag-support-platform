"""
============================================================
Configuration Module
File: app/core/config.py

Purpose:
    Centralizes all application configuration settings. Stores application configuration.

Used By:
✓ app/main.py
✓ AI Service (future)
✓ Logging (future)
✓ Database (future)

Responsibilities:
    - Load environment variables from .env
    - Validate configuration values
    - Provide a single Settings instance
    - Prevent configuration duplication

Used By:
    - AI Service
    - FastAPI Routes
    - Future RAG Components

Engineering Principle:
    Configuration should be centralized and never hardcoded
    throughout the application.

Sprint:
    Sprint 2 – GPT-Powered Support Assistant
============================================================
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Represents the application's configuration.

    Every attribute in this class maps to an environment
    variable in the .env file.

    Example:

        OPENAI_API_KEY -> settings.openai_api_key

    Benefits:
        - Type validation
        - Default values
        - Automatic loading from .env
    """

    # ---------------------------------------------------------
    # Application Settings
    # ---------------------------------------------------------

    app_name: str = "Enterprise Multi-Agent RAG Customer Support Platform"
    environment: str = "development"
    app_version: str = "0.1.0"
    

    # ---------------------------------------------------------
    # OpenAI Settings
    # ---------------------------------------------------------

    openai_api_key: str
    openai_model: str = "gpt-5"
    openai_temperature: float = 0.3
    openai_max_tokens: int = 1000
    openai_embedding_model: str

    # ---------------------------------------------------------
    # Tell Pydantic where configuration comes from
    # ---------------------------------------------------------

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )


@lru_cache
def get_settings() -> Settings:
    """
    Returns a cached Settings instance.

    Why cache?

    Reading the .env file repeatedly is unnecessary.
    We create one Settings object and reuse it
    throughout the application's lifetime.
    """
    return Settings()


# ---------------------------------------------------------
# Global Settings Instance
# ---------------------------------------------------------
#
# Import this object anywhere in the application:
#
# from app.core.config import settings
#
# Example:
#
# print(settings.openai_model)
#
# ---------------------------------------------------------

settings = get_settings()