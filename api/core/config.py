from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
	api_name: str = 'AI Vision Chat API'
	openai_api_key: str | None = None
	anthropic_api_key: str | None = None
	database_url: str | None = None
	llm_provider: str = 'stub'
	enable_yolo: bool = False
	enable_clip: bool = False

	class Config:
		env_file = '.env'

settings = Settings()

# Set environment variables for AI models
os.environ.setdefault('ENABLE_YOLO', '1' if settings.enable_yolo else '0')
os.environ.setdefault('ENABLE_CLIP', '1' if settings.enable_clip else '0')
os.environ.setdefault('LLM_PROVIDER', settings.llm_provider)
if settings.openai_api_key:
	os.environ.setdefault('OPENAI_API_KEY', settings.openai_api_key)
if settings.anthropic_api_key:
	os.environ.setdefault('ANTHROPIC_API_KEY', settings.anthropic_api_key)
