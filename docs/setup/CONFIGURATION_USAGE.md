# Configuration Usage Guide

Code examples and patterns for using configuration in the Email Generator App.

## 📚 Basic Usage

### Import Configuration

```python
from config.config_loader import Config

# Access any configuration value
api_key = Config.OPENAI_API_KEY
primary_model = Config.PRIMARY_MODEL
temperature = Config.TEMPERATURE_CREATIVE
```

### Quick Access Functions

```python
from config.config_loader import (
    get_openai_api_key,
    get_primary_model,
    get_fallback_model,
    is_production,
    is_development
)

key = get_openai_api_key()
model = get_primary_model()
is_prod = is_production()
```

---

## 🤖 Using Config in Agents

### Example: Input Parser Agent

```python
from config.config_loader import Config
from langchain_openai import ChatOpenAI

class InputParserAgent:
    def __init__(self):
        self.api_key = Config.OPENAI_API_KEY
        self.temperature = Config.AGENT_INPUT_PARSER_TEMPERATURE
        self.max_tokens = Config.MAX_TOKENS_DEFAULT
        
        self.llm = ChatOpenAI(
            model=Config.PRIMARY_MODEL,
            temperature=self.temperature,
            max_tokens=self.max_tokens,
            api_key=self.api_key
        )
    
    def parse_input(self, prompt: str):
        return self.llm.invoke(prompt)
```

### Example: Router Agent with Fallback

```python
from config.config_loader import Config

class RouterAgent:
    def decide_routing(self, task_type: str):
        if Config.ENABLE_MCP_ROUTING:
            return {
                "primary_model": Config.PRIMARY_MODEL,
                "fallback_model": Config.FALLBACK_MODEL
            }
        else:
            return {
                "primary_model": Config.PRIMARY_MODEL,
                "fallback_model": None
            }
```

### Example: Draft Writer with Feature Flags

```python
from config.config_loader import Config

class DraftWriterAgent:
    def generate_draft(self, prompt: str):
        use_cache = Config.ENABLE_CACHE
        use_analytics = Config.ENABLE_ANALYTICS
        
        # Adjust temperature by environment
        if Config.APP_ENV == "production":
            temperature = Config.TEMPERATURE_BALANCED
        else:
            temperature = Config.TEMPERATURE_CREATIVE
        
        response = self.llm.invoke(prompt)
        
        if use_analytics:
            self.track_usage(response)
        
        return response
```

---

## 🔄 Conditional Logic Based on Config

### Environment-Based Behavior

```python
from config.config_loader import Config, is_production, is_development

if is_development():
    log_level = "DEBUG"
    enable_profiling = True
    enable_tracing = True
elif is_production():
    log_level = "ERROR"
    enable_profiling = False
    enable_tracing = False
else:  # staging
    log_level = "INFO"
    enable_profiling = True
    enable_tracing = True
```

### Feature-Based Logic

```python
from config.config_loader import Config

# Personalization
if Config.ENABLE_PERSONALIZATION:
    personalized_email = personalizer.personalize(draft, profile)
else:
    personalized_email = draft

# Memory
if Config.ENABLE_MEMORY:
    manager.save_to_history(email)

# Logging
if Config.ENABLE_LOGGING:
    logger.info("Email generated successfully")

# Caching
if Config.ENABLE_CACHE:
    cache.set(key, result, ttl=Config.CACHE_TTL)
```

### Fallback Logic with Error Handling

```python
from config.config_loader import Config
import anthropic
from langchain_openai import ChatOpenAI

def get_llm():
    try:
        # Try primary model
        return ChatOpenAI(
            model=Config.PRIMARY_MODEL,
            api_key=Config.OPENAI_API_KEY,
            temperature=Config.TEMPERATURE_BALANCED
        )
    except Exception as e:
        if Config.ENABLE_FALLBACK:
            # Try Anthropic
            if Config.ANTHROPIC_API_KEY:
                return anthropic.Anthropic(
                    api_key=Config.ANTHROPIC_API_KEY
                )
            # Try fallback OpenAI model
            else:
                return ChatOpenAI(
                    model=Config.FALLBACK_MODEL,
                    api_key=Config.OPENAI_API_KEY
                )
        else:
            raise e
```

---

## 🎨 Working with Tones & Intents

```python
from config.config_loader import Config

# Available tones
available_tones = Config.AVAILABLE_TONES
# Output: ['formal', 'friendly', 'assertive', ...]

# Available intents
available_intents = Config.EMAIL_INTENTS
# Output: ['outreach', 'follow_up', 'apology', ...]

# Validate tone
def validate_tone(tone: str) -> bool:
    return tone in Config.AVAILABLE_TONES

# Get temperature for tone
def get_temperature_for_tone(tone: str) -> float:
    if tone in ["formal", "assertive"]:
        return Config.TEMPERATURE_STRICT
    elif tone in ["friendly", "casual"]:
        return Config.TEMPERATURE_CREATIVE
    else:
        return Config.TEMPERATURE_BALANCED
```

---

## 💾 Storage & File Configuration

```python
from config.config_loader import Config
from src.memory.user_profiles import UserProfileManager
import json

# Initialize with configured paths
profile_manager = UserProfileManager(Config.USER_PROFILES_PATH)

# Use configured logging path
logging_config = {
    "filename": Config.LOG_FILE,
    "level": Config.LOG_LEVEL,
    "format": Config.LOG_FORMAT
}

# Access tone samples directory
tone_samples_dir = Config.TONE_SAMPLES_PATH

# Read tone samples
tone_files = []
import os
for file in os.listdir(tone_samples_dir):
    if file.endswith('.json'):
        tone_files.append(file)
```

---

## 🌐 Streamlit UI Configuration

```python
import streamlit as st
from config.config_loader import Config

# Set page configuration based on config
st.set_page_config(
    page_title=Config.APP_NAME,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply theme
if Config.STREAMLIT_THEME == "dark":
    theme_color = "#FF6C00"
else:
    theme_color = "#1f77b4"

# Use debug mode
if Config.DEBUG_MODE:
    st.info("Running in DEBUG mode")

# Show configuration in development
if Config.APP_ENV == "development":
    with st.expander("⚙️ Configuration (Dev Only)"):
        st.json({
            "app_env": Config.APP_ENV,
            "primary_model": Config.PRIMARY_MODEL,
            "debug_mode": Config.DEBUG_MODE
        })
```

---

## ☁️ AWS Configuration Usage

```python
import boto3
from config.config_loader import Config

# Initialize AWS S3 client
s3_client = boto3.client(
    's3',
    region_name=Config.AWS_REGION,
    aws_access_key_id=Config.AWS_ACCESS_KEY_ID,
    aws_secret_access_key=Config.AWS_SECRET_ACCESS_KEY
)

# Upload file to S3
def upload_to_s3(local_file: str, key: str):
    s3_client.upload_file(
        local_file,
        Config.AWS_S3_BUCKET,
        f"{Config.AWS_S3_PREFIX}{key}"
    )

# CloudWatch logging
logs_client = boto3.client(
    'logs',
    region_name=Config.AWS_REGION
)

def log_to_cloudwatch(message: str):
    import time
    logs_client.put_log_events(
        logGroupName=Config.AWS_CLOUDWATCH_LOG_GROUP,
        logStreamName=Config.AWS_CLOUDWATCH_LOG_STREAM,
        logEvents=[{
            'timestamp': int(time.time() * 1000),
            'message': message
        }]
    )
```

---

## 🔐 Security Best Practices

### ✅ Safe Usage

```python
# ✅ GOOD: Use Config class
from config.config_loader import Config
api_key = Config.OPENAI_API_KEY

# ✅ GOOD: Validate before using
if Config.OPENAI_API_KEY:
    client = OpenAI(api_key=Config.OPENAI_API_KEY)

# ✅ GOOD: Never log sensitive info
if Config.DEBUG_MODE:
    logger.debug("Processing request")  # NO key data!
```

### ❌ Unsafe Usage

```python
# ❌ BAD: Hardcode values
api_key = "sk-123456789"

# ❌ BAD: Log API keys
logger.debug(f"Using key: {Config.OPENAI_API_KEY}")

# ❌ BAD: Commit .env to git
with open('.env') as f:
    git.add('.env')  # NO!
```

---

## 📊 Configuration Validation

### Validate at Startup

```python
from config.config_loader import Config

def validate_config():
    """Validate configuration on app startup."""
    try:
        Config.validate_required_keys()
        print("✅ Configuration validated")
        return True
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        return False

# Call in main
if __name__ == "__main__":
    if validate_config():
        run_application()
    else:
        exit(1)
```

### Print Configuration Summary

```python
from config.config_loader import Config

# On app startup
Config.print_config_summary()

# Or get as dictionary
config_dict = Config.get_all_config()
for key, value in config_dict.items():
    if 'KEY' not in key:  # Don't print secrets
        print(f"{key}: {value}")
```

---

## 🧪 Testing with Configuration

### Mock Configuration for Tests

```python
from unittest.mock import patch
import pytest
from config.config_loader import Config

@pytest.fixture
def mock_config():
    with patch.object(Config, 'OPENAI_API_KEY', 'test-key'):
        with patch.object(Config, 'APP_ENV', 'development'):
            yield Config

def test_agent_with_mock_config(mock_config):
    agent = InputParserAgent()
    assert agent.api_key == 'test-key'
    assert Config.APP_ENV == 'development'
```

### Test Different Configurations

```python
import pytest
from unittest.mock import patch
from config.config_loader import Config

def test_production_config():
    """Test with production settings."""
    with patch.object(Config, 'APP_ENV', 'production'):
        with patch.object(Config, 'DEBUG_MODE', False):
            assert Config.LOG_LEVEL == 'ERROR'

def test_development_config():
    """Test with development settings."""
    with patch.object(Config, 'APP_ENV', 'development'):
        with patch.object(Config, 'DEBUG_MODE', True):
            assert Config.LOG_LEVEL == 'DEBUG'
```

---

## 🔄 Environment Variable Precedence

The configuration loader follows this priority order:

1. **Direct environment variables** (highest priority)
   ```bash
   export OPENAI_API_KEY=sk-prod-key
   python main.py  # Uses sk-prod-key
   ```

2. **.env file** (recommended for development)
   ```env
   OPENAI_API_KEY=sk-dev-key
   ```

3. **Default values** (lowest priority)
   ```python
   OPENAI_PRIMARY_MODEL = "gpt-4-turbo-preview"
   ```

---

## 📝 Adding New Configuration

### Step 1: Add to .env
```env
MY_NEW_CONFIG=value
MY_NEW_TIMEOUT=30
```

### Step 2: Add to config_loader.py
```python
class Config:
    MY_NEW_CONFIG: str = os.getenv("MY_NEW_CONFIG", "default")
    MY_NEW_TIMEOUT: int = int(os.getenv("MY_NEW_TIMEOUT", "30"))
```

### Step 3: Use in Code
```python
from config.config_loader import Config

value = Config.MY_NEW_CONFIG
timeout = Config.MY_NEW_TIMEOUT
```

---

## 🚀 Deployment Configuration

### Development Setup
```bash
cp .env.example .env
# Edit .env with development keys
python config/config_loader.py  # Verify
python main.py --test  # Test
```

### Staging Setup
```bash
# Set environment variables
export OPENAI_API_KEY=sk-staging-key
export APP_ENV=staging
export DEBUG_MODE=false
streamlit run src/ui/streamlit_app.py
```

### Production Setup (AWS)
```bash
# Store in AWS Secrets Manager
aws secretsmanager create-secret \
  --name email-generator/prod \
  --secret-string file://prod-secrets.json

# In Docker/Lambda, configure to fetch from Secrets Manager
# (see ../deployment/AWS.md for details)
```

---

## ⚡ Quick Reference

| Task | Code |
|------|------|
| Get API key | `Config.OPENAI_API_KEY` |
| Get model | `Config.PRIMARY_MODEL` |
| Check if prod | `Config.APP_ENV == "production"` |
| Get temperature | `Config.TEMPERATURE_BALANCED` |
| Check feature | `Config.ENABLE_PERSONALIZATION` |
| Validate config | `Config.validate_required_keys()` |
| Print summary | `Config.print_config_summary()` |
| Get all config | `Config.get_all_config()` |

---

## 📞 Support

- **Setup Issues?** → See CONFIGURATION_SETUP.md
- **API Keys?** → See API_KEYS_AND_VARIABLES.md
- **Deployment?** → See ../deployment/AWS.md
- **Need More Examples?** → Check `/src/agents/` for agent implementations
