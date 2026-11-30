from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    api_key: str = Field(validation_alias="OPENROUTER_API_KEY")
    model: str = Field(validation_alias="OPENROUTER_MODEL")
    base_url: str = Field(validation_alias="OPENROUTER_BASE_URL")
    max_tokens: int = Field(validation_alias="MAX_TOKENS")



settings = Settings()