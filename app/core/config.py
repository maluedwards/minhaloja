from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DB_PASSWORD: str

    DATABASE_URL: str = (
    "postgresql+psycopg2://minhaloja_user:"
    "{password}@localhost:5432/minhaloja"
    )

    @property
    def database_url(self) -> str:
        return self.DATABASE_URL.format(password=self.DB_PASSWORD)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )


settings = Settings()