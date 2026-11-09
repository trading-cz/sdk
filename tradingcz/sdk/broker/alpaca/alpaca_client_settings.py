"""
Pydantic settings for Alpaca trading client.
"""

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class AlpacaClientSettings(BaseSettings):
    """Alpaca credentials (lazy-loaded per provider selection)."""

    model_config = SettingsConfigDict(env_prefix="ALPACA_", extra="ignore")

    api_key: SecretStr = Field(..., description="Alpaca API key")
    secret_key: SecretStr = Field(..., description="Alpaca secret key")
