from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):

	AZURE_CLIENT_ID: str
	AZURE_CLIENT_SECRET: str
	AZURE_TENANT_ID: str
	AZURE_AUTHORITY: str

	APP_NAME: str = "PIT Auth Service"
	ENVIRONMENT: str = "development"
	SECRET_KEY: str

	API_V1_PREFIX: str = "/api/v1"

	class Config:
		env_file = ".env"
		case_sensitive = True

@lru_cache()
def get_settings():
	return Settings()