from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Configurações locais do laboratório."""

    database_url: str = f"sqlite:///{ROOT_DIR / 'var' / 'atlas.db'}"
    seed: int = 42

    model_config = SettingsConfigDict(env_prefix="ATLAS_", env_file=".env")


settings = Settings()
