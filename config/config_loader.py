"""Configuration loader for Email Generator App.

This module loads all configuration from .env file and provides a centralized
way to access all environment variables and settings.
"""
import os
from typing import Dict, Any, Optional
from dotenv import load_dotenv


# Load environment variables from .env file
load_dotenv()


class Config:
    """Centralized configuration manager."""
    
    # ========================================================================
    # OPENAI CONFIGURATION
    # ========================================================================
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_PRIMARY_MODEL: str = os.getenv(
        "OPENAI_PRIMARY_MODEL",
        "gpt-4-turbo-preview"
    )
    OPENAI_FALLBACK_MODEL: str = os.getenv(
        "OPENAI_FALLBACK_MODEL",
        "gpt-3.5-turbo"
    )
    
    # ========================================================================
    # ANTHROPIC CONFIGURATION
    # ========================================================================
    ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")
    ANTHROPIC_MODEL: str = os.getenv(
        "ANTHROPIC_MODEL",
        "claude-3-sonnet-20240229"
    )
    
    # ========================================================================
    # COHERE CONFIGURATION
    # ========================================================================
    COHERE_API_KEY: str = os.getenv("COHERE_API_KEY", "")
    COHERE_MODEL: str = os.getenv("COHERE_MODEL", "command-r")
    
    # ========================================================================
    # GOOGLE CONFIGURATION
    # ========================================================================
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-pro")
    
    # ========================================================================
    # SERPAPI CONFIGURATION
    # ========================================================================
    SERPAPI_API_KEY: str = os.getenv("SERPAPI_API_KEY", "")
    
    # ========================================================================
    # LANGSMITH & LANGCHAIN CONFIGURATION
    # ========================================================================
    LANGSMITH_API_KEY: str = os.getenv("LANGSMITH_API_KEY", "")
    LANGSMITH_PROJECT: str = os.getenv(
        "LANGSMITH_PROJECT",
        "email-generator-project"
    )
    LANGCHAIN_API_KEY: str = os.getenv("LANGCHAIN_API_KEY", "")
    LANGCHAIN_TRACING_V2: bool = os.getenv(
        "LANGCHAIN_TRACING_V2",
        "true"
    ).lower() == "true"
    LANGCHAIN_ENDPOINT: str = os.getenv(
        "LANGCHAIN_ENDPOINT",
        "https://api.smith.langchain.com"
    )
    
    # ========================================================================
    # APPLICATION CONFIGURATION
    # ========================================================================
    APP_NAME: str = os.getenv("APP_NAME", "Email Generator")
    APP_ENV: str = os.getenv("APP_ENV", "development")
    DEBUG_MODE: bool = os.getenv(
        "DEBUG_MODE",
        "true"
    ).lower() == "true"
    
    # ========================================================================
    # MODEL CONFIGURATION
    # ========================================================================
    PRIMARY_MODEL: str = os.getenv(
        "PRIMARY_MODEL",
        "gpt-4-turbo-preview"
    )
    FALLBACK_MODEL: str = os.getenv("FALLBACK_MODEL", "gpt-3.5-turbo")
    TEMPERATURE_STRICT: float = float(
        os.getenv("TEMPERATURE_STRICT", "0.3")
    )
    TEMPERATURE_BALANCED: float = float(
        os.getenv("TEMPERATURE_BALANCED", "0.5")
    )
    TEMPERATURE_CREATIVE: float = float(
        os.getenv("TEMPERATURE_CREATIVE", "0.7")
    )
    MAX_TOKENS_DEFAULT: int = int(
        os.getenv("MAX_TOKENS_DEFAULT", "1024")
    )
    MAX_TOKENS_DRAFT: int = int(os.getenv("MAX_TOKENS_DRAFT", "800"))
    MAX_TOKENS_REVIEW: int = int(os.getenv("MAX_TOKENS_REVIEW", "500"))
    
    # ========================================================================
    # FEATURE FLAGS
    # ========================================================================
    ENABLE_MCP_ROUTING: bool = os.getenv(
        "ENABLE_MCP_ROUTING",
        "true"
    ).lower() == "true"
    ENABLE_FALLBACK: bool = os.getenv(
        "ENABLE_FALLBACK",
        "true"
    ).lower() == "true"
    ENABLE_MEMORY: bool = os.getenv(
        "ENABLE_MEMORY",
        "true"
    ).lower() == "true"
    ENABLE_PERSONALIZATION: bool = os.getenv(
        "ENABLE_PERSONALIZATION",
        "true"
    ).lower() == "true"
    ENABLE_LOGGING: bool = os.getenv(
        "ENABLE_LOGGING",
        "true"
    ).lower() == "true"
    ENABLE_ANALYTICS: bool = os.getenv(
        "ENABLE_ANALYTICS",
        "true"
    ).lower() == "true"
    
    # ========================================================================
    # STORAGE CONFIGURATION
    # ========================================================================
    USER_PROFILES_PATH: str = os.getenv(
        "USER_PROFILES_PATH",
        "src/memory/user_profiles.json"
    )
    ROUTING_MEMORY_PATH: str = os.getenv(
        "ROUTING_MEMORY_PATH",
        "src/memory/routing_memory.json"
    )
    TONE_SAMPLES_PATH: str = os.getenv(
        "TONE_SAMPLES_PATH",
        "data/tone_samples"
    )
    
    # ========================================================================
    # STREAMLIT CONFIGURATION
    # ========================================================================
    STREAMLIT_THEME: str = os.getenv("STREAMLIT_THEME", "light")
    STREAMLIT_PAGE_WIDTH: int = int(
        os.getenv("STREAMLIT_PAGE_WIDTH", "1400")
    )
    STREAMLIT_SERVER_PORT: int = int(
        os.getenv("STREAMLIT_SERVER_PORT", "8501")
    )
    STREAMLIT_SERVER_ADDRESS: str = os.getenv(
        "STREAMLIT_SERVER_ADDRESS",
        "0.0.0.0"
    )
    STREAMLIT_SERVER_HEADLESS: bool = os.getenv(
        "STREAMLIT_SERVER_HEADLESS",
        "false"
    ).lower() == "true"
    
    # ========================================================================
    # LOGGING CONFIGURATION
    # ========================================================================
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", "logs/email_generator.log")
    LOG_FORMAT: str = os.getenv("LOG_FORMAT", "json")
    
    # ========================================================================
    # AWS CONFIGURATION
    # ========================================================================
    AWS_REGION: str = os.getenv("AWS_REGION", "us-east-1")
    AWS_ACCESS_KEY_ID: str = os.getenv("AWS_ACCESS_KEY_ID", "")
    AWS_SECRET_ACCESS_KEY: str = os.getenv("AWS_SECRET_ACCESS_KEY", "")
    AWS_S3_BUCKET: str = os.getenv("AWS_S3_BUCKET", "email-generator-app")
    AWS_S3_PREFIX: str = os.getenv("AWS_S3_PREFIX", "user-data/")
    AWS_CLOUDWATCH_LOG_GROUP: str = os.getenv(
        "AWS_CLOUDWATCH_LOG_GROUP",
        "/aws/ecs/email-generator"
    )
    AWS_CLOUDWATCH_LOG_STREAM: str = os.getenv(
        "AWS_CLOUDWATCH_LOG_STREAM",
        "email-generation-logs"
    )
    
    # ========================================================================
    # EMAIL SERVICE CONFIGURATION
    # ========================================================================
    SMTP_SERVER: str = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USERNAME: str = os.getenv("SMTP_USERNAME", "")
    SMTP_PASSWORD: str = os.getenv("SMTP_PASSWORD", "")
    SENDGRID_API_KEY: str = os.getenv("SENDGRID_API_KEY", "")
    SENDGRID_FROM_EMAIL: str = os.getenv(
        "SENDGRID_FROM_EMAIL",
        "noreply@emailgenerator.com"
    )
    
    # ========================================================================
    # MONITORING & ANALYTICS
    # ========================================================================
    SENTRY_DSN: str = os.getenv("SENTRY_DSN", "")
    DATADOG_API_KEY: str = os.getenv("DATADOG_API_KEY", "")
    DATADOG_APP_KEY: str = os.getenv("DATADOG_APP_KEY", "")
    
    # ========================================================================
    # AUTHENTICATION
    # ========================================================================
    JWT_SECRET: str = os.getenv(
        "JWT_SECRET",
        "your_super_secret_jwt_key_change_this_in_production"
    )
    GOOGLE_OAUTH_CLIENT_ID: str = os.getenv("GOOGLE_OAUTH_CLIENT_ID", "")
    GOOGLE_OAUTH_CLIENT_SECRET: str = os.getenv(
        "GOOGLE_OAUTH_CLIENT_SECRET",
        ""
    )
    
    # ========================================================================
    # RATE LIMITING & SECURITY
    # ========================================================================
    RATE_LIMIT_REQUESTS: int = int(
        os.getenv("RATE_LIMIT_REQUESTS", "100")
    )
    RATE_LIMIT_PERIOD: int = int(os.getenv("RATE_LIMIT_PERIOD", "3600"))
    API_TIMEOUT: int = int(os.getenv("API_TIMEOUT", "30"))
    
    # ========================================================================
    # CACHE CONFIGURATION
    # ========================================================================
    ENABLE_CACHE: bool = os.getenv(
        "ENABLE_CACHE",
        "true"
    ).lower() == "true"
    CACHE_TTL: int = int(os.getenv("CACHE_TTL", "3600"))
    CACHE_TYPE: str = os.getenv("CACHE_TYPE", "simple")
    
    # ========================================================================
    # ADVANCED LLM CONFIGURATION - Per Agent Temperature
    # ========================================================================
    AGENT_INPUT_PARSER_TEMPERATURE: float = float(
        os.getenv("AGENT_INPUT_PARSER_TEMPERATURE", "0.3")
    )
    AGENT_INTENT_DETECTOR_TEMPERATURE: float = float(
        os.getenv("AGENT_INTENT_DETECTOR_TEMPERATURE", "0.3")
    )
    AGENT_TONE_STYLIST_TEMPERATURE: float = float(
        os.getenv("AGENT_TONE_STYLIST_TEMPERATURE", "0.5")
    )
    AGENT_DRAFT_WRITER_TEMPERATURE: float = float(
        os.getenv("AGENT_DRAFT_WRITER_TEMPERATURE", "0.7")
    )
    AGENT_PERSONALIZER_TEMPERATURE: float = float(
        os.getenv("AGENT_PERSONALIZER_TEMPERATURE", "0.6")
    )
    AGENT_REVIEWER_TEMPERATURE: float = float(
        os.getenv("AGENT_REVIEWER_TEMPERATURE", "0.3")
    )
    AGENT_ROUTER_TEMPERATURE: float = float(
        os.getenv("AGENT_ROUTER_TEMPERATURE", "0.2")
    )
    
    # ========================================================================
    # TONE AND STYLE CONFIGURATION
    # ========================================================================
    AVAILABLE_TONES: list = os.getenv(
        "AVAILABLE_TONES",
        "formal,friendly,assertive,apologetic,inspirational,casual,urgent"
    ).split(",")
    
    EMAIL_INTENTS: list = os.getenv(
        "EMAIL_INTENTS",
        "outreach,follow_up,apology,information,invitation,request,"
        "feedback,congratulations,reminder,negotiation"
    ).split(",")
    
    @classmethod
    def get_all_config(cls) -> Dict[str, Any]:
        """Get all configuration as dictionary."""
        return {
            key: getattr(cls, key)
            for key in dir(cls)
            if not key.startswith("_") and key.isupper()
        }
    
    @classmethod
    def validate_required_keys(cls) -> Dict[str, bool]:
        """Validate that all required API keys are configured."""
        required_keys = {
            "OPENAI_API_KEY": "OpenAI API Key is required for core functionality",
            "LANGCHAIN_API_KEY": "LangChain API Key for tracing (optional)",
        }
        
        validation = {}
        for key, description in required_keys.items():
            value = getattr(cls, key, "")
            is_valid = bool(value) and "your_" not in value.lower()
            validation[key] = is_valid
            
            if not is_valid:
                print(f"⚠️  {description}")
        
        return validation
    
    @classmethod
    def print_config_summary(cls) -> None:
        """Print configuration summary."""
        print("\n" + "=" * 70)
        print("EMAIL GENERATOR CONFIGURATION SUMMARY")
        print("=" * 70)
        
        print("\n📦 CORE LLM MODELS:")
        print(f"  • Primary Model: {cls.PRIMARY_MODEL}")
        print(f"  • Fallback Model: {cls.FALLBACK_MODEL}")
        
        print("\n🔌 API KEYS STATUS:")
        print(f"  • OpenAI: {'✅ Configured' if cls.OPENAI_API_KEY else '❌ Missing'}")
        print(f"  • Anthropic: {'✅ Configured' if cls.ANTHROPIC_API_KEY else '⚠️  Optional'}")
        print(f"  • Cohere: {'✅ Configured' if cls.COHERE_API_KEY else '⚠️  Optional'}")
        print(f"  • Google: {'✅ Configured' if cls.GOOGLE_API_KEY else '⚠️  Optional'}")
        print(f"  • SerpAPI: {'✅ Configured' if cls.SERPAPI_API_KEY else '⚠️  Optional'}")
        
        print("\n⚙️  FEATURE FLAGS:")
        print(f"  • MCP Routing: {'🟢 Enabled' if cls.ENABLE_MCP_ROUTING else '🔴 Disabled'}")
        print(f"  • Fallback: {'🟢 Enabled' if cls.ENABLE_FALLBACK else '🔴 Disabled'}")
        print(f"  • Memory: {'🟢 Enabled' if cls.ENABLE_MEMORY else '🔴 Disabled'}")
        print(f"  • Personalization: {'🟢 Enabled' if cls.ENABLE_PERSONALIZATION else '🔴 Disabled'}")
        
        print("\n🎨 EMAIL CONFIGURATION:")
        print(f"  • Available Tones: {', '.join(cls.AVAILABLE_TONES)}")
        print(f"  • Email Intents: {len(cls.EMAIL_INTENTS)} types")
        
        print("\n📊 ENVIRONMENT:")
        print(f"  • App Environment: {cls.APP_ENV}")
        print(f"  • Debug Mode: {'🟢 Enabled' if cls.DEBUG_MODE else '🔴 Disabled'}")
        
        print("\n💾 STORAGE:")
        print(f"  • User Profiles: {cls.USER_PROFILES_PATH}")
        print(f"  • Routing Memory: {cls.ROUTING_MEMORY_PATH}")
        
        print("\n" + "=" * 70 + "\n")


# For backward compatibility and easy access
def get_config() -> Config:
    """Get Config class instance."""
    return Config()


# Quick access functions
def get_openai_api_key() -> str:
    """Get OpenAI API key."""
    return Config.OPENAI_API_KEY


def get_primary_model() -> str:
    """Get primary model name."""
    return Config.PRIMARY_MODEL


def get_fallback_model() -> str:
    """Get fallback model name."""
    return Config.FALLBACK_MODEL


def is_production() -> bool:
    """Check if running in production."""
    return Config.APP_ENV == "production"


def is_development() -> bool:
    """Check if running in development."""
    return Config.APP_ENV == "development"


if __name__ == "__main__":
    # Print configuration summary when module is run directly
    Config.print_config_summary()
    Config.validate_required_keys()
