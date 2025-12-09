"""Application configuration."""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# LLM Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
COHERE_API_KEY = os.getenv("COHERE_API_KEY")

# Model Configuration
PRIMARY_MODEL = "gpt-4-turbo-preview"
FALLBACK_MODEL = "gpt-3.5-turbo"
COHERE_MODEL = "command-r"

# Temperature settings
TEMPERATURE_STRICT = 0.3  # For parsing, intent detection
TEMPERATURE_BALANCED = 0.5  # For tone styling
TEMPERATURE_CREATIVE = 0.7  # For draft writing

# Max tokens
MAX_TOKENS_DEFAULT = 1024
MAX_TOKENS_DRAFT = 800
MAX_TOKENS_REVIEW = 500

# Storage paths
USER_PROFILES_PATH = "src/memory/user_profiles.json"
ROUTING_MEMORY_PATH = "src/memory/routing_memory.json"
TONE_SAMPLES_PATH = "data/tone_samples"

# Streamlit Configuration
STREAMLIT_THEME = "light"
STREAMLIT_PAGE_WIDTH = 1400

# Available tones
AVAILABLE_TONES = [
    "formal",
    "friendly",
    "assertive",
    "apologetic",
    "inspirational",
    "casual",
    "urgent"
]

# Email intents
EMAIL_INTENTS = [
    "outreach",
    "follow_up",
    "apology",
    "information",
    "invitation",
    "request",
    "feedback",
    "congratulations",
    "reminder",
    "negotiation"
]

# Feature flags
ENABLE_MCP_ROUTING = True
ENABLE_FALLBACK = True
ENABLE_MEMORY = True
ENABLE_PERSONALIZATION = True
