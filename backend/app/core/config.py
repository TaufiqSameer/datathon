from pydantic_settings import BaseSettings,SettingsConfigDict;

class Settings(BaseSettings):
    app_name : str;
    database_url : str;
    secret_key : str;
    algorithm_used : str;
    token_duration : int;
    
    GEMINI_API_KEY : str;
    
    NEO4J_URI: str = ""
    NEO4J_USERNAME: str = ""
    NEO4J_PASSWORD: str = ""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore"
    )

settings = Settings();