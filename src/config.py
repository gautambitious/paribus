from pydantic import Field, field_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with validation."""

    BASE_URL: str = Field(
        default="https://hospital-directory.onrender.com/docs",
        description="Base URL for the hospital directory API",
    )
    DATABASE_URL: str = Field(
        default="sqlite+aiosqlite:///./hospitals.db",
        description="Database connection URL",
    )

    @field_validator("BASE_URL")
    @classmethod
    def validate_base_url(cls, v: str) -> str:
        """Validate that BASE_URL is properly formatted."""
        if not v.startswith(("http://", "https://")):
            raise ValueError("BASE_URL must start with http:// or https://")
        return v

    @field_validator("DATABASE_URL")
    @classmethod
    def validate_database_url(cls, v: str) -> str:
        """Validate that DATABASE_URL uses sqlite+aiosqlite driver."""
        if not v.startswith("sqlite+aiosqlite://"):
            raise ValueError("DATABASE_URL must use sqlite+aiosqlite driver")
        return v

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
