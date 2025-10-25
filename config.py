import os
from decouple import config

class Config:
    """Application configuration settings"""
    
    # OpenAI Configuration
    OPENAI_API_KEY = config('OPENAI_API_KEY', default='')
    OPENAI_MODEL = config('OPENAI_MODEL', default='gpt-4o-mini')
    OPENAI_MAX_TOKENS = config('OPENAI_MAX_TOKENS', default=1500, cast=int)
    OPENAI_TEMPERATURE = config('OPENAI_TEMPERATURE', default=0.0, cast=float)
    
    # SerpAPI Configuration (Optional)
    SERPAPI_KEY = config('SERPAPI_KEY', default='')
    
    # Flask Configuration
    HOST = config('FLASK_HOST', default='127.0.0.1')
    PORT = config('FLASK_PORT', default=5000, cast=int)
    DEBUG = config('FLASK_DEBUG', default=True, cast=bool)
    
    # CORS Configuration
    CORS_ORIGINS = config('CORS_ORIGINS', default='*')
    
    @classmethod
    def validate_config(cls):
        """Validate that required configuration is present"""
        missing_configs = []
        warnings = []
        
        # Required configurations
        if not cls.OPENAI_API_KEY:
            missing_configs.append('OPENAI_API_KEY')
        
        # Optional but recommended configurations
        if not cls.SERPAPI_KEY:
            warnings.append('SERPAPI_KEY (Company research will use fallback mode)')
        
        if missing_configs:
            raise ValueError(f"Missing required configuration: {', '.join(missing_configs)}")
        
        if warnings:
            import logging
            logger = logging.getLogger(__name__)
            logger.warning(f"Optional configuration missing: {', '.join(warnings)}")
        
        return True
    
    @classmethod
    def get_status(cls):
        """Get configuration status for health checks"""
        return {
            "openai_configured": bool(cls.OPENAI_API_KEY),
            "serpapi_configured": bool(cls.SERPAPI_KEY),
            "host": cls.HOST,
            "port": cls.PORT,
            "debug": cls.DEBUG
        } 