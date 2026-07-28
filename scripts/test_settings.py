from src.config import settings

print(f"API Key Loaded: {settings.gemini_api_key[:10]}...")
print(f"Model: {repr(settings.gemini_model)}")