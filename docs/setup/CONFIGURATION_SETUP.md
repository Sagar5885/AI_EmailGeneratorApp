# Configuration Setup Guide

Complete step-by-step guide to configure the Email Generator App.

## 📋 Table of Contents

1. [Quick Setup (3 minutes)](#-quick-setup-3-minutes)
2. [Detailed Setup](#-detailed-setup)
3. [Verify Configuration](#-verify-configuration)
4. [Common Issues](#-common-issues)

---

## ⚡ Quick Setup (3 minutes)

### Step 1: Copy Environment Template
```bash
cp .env.example .env
```

### Step 2: Edit .env with Your Keys
```bash
nano .env  # or use your preferred editor
```

Add at minimum:
```env
OPENAI_API_KEY=sk-your_actual_key_here
```

### Step 3: Verify Setup
```bash
python config/config_loader.py
```

Expected output: Shows your configuration loaded successfully ✅

---

## 📋 Detailed Setup

### Main Configuration File: `.env`

Located at: `EmailGeneratorApp/.env`

**Purpose**: Central location for ALL API keys and application settings

**Security**: 
- ✅ Always add to `.gitignore` (already done)
- ✅ Never commit to git
- ✅ Never share with others

#### Available Configuration Variables

See [API Keys and Variables Reference](API_KEYS_AND_VARIABLES.md) for complete list.

#### How to Create

```bash
# 1. Copy the template
cp .env.example .env

# 2. Open in your editor
nano .env

# 3. Uncomment and add your actual values
OPENAI_API_KEY=sk-your_actual_key_here
COHERE_API_KEY=your_cohere_key_here
# ... etc

# 4. Verify it's in .gitignore
grep ".env" .gitignore
# Output should show: .env
```

### Configuration Hierarchy

The application loads configuration in this order (first found wins):

1. **Environment Variables** (highest priority)
   ```bash
   export OPENAI_API_KEY=sk-your-key
   python main.py
   ```

2. **.env File** (recommended for development)
   ```env
   OPENAI_API_KEY=sk-your-key
   ```

3. **Hardcoded Defaults** (lowest priority)
   ```python
   DEFAULT_MODEL = "gpt-4-turbo-preview"
   ```

### Using Configuration in Your Code

#### Import Configuration

```python
from config.config_loader import Config

# Access any value
api_key = Config.OPENAI_API_KEY
model = Config.PRIMARY_MODEL
is_prod = Config.APP_ENV == "production"
```

#### Quick-Access Functions

```python
from config.config_loader import (
    get_openai_api_key,
    get_primary_model,
    is_production,
    is_development
)

key = get_openai_api_key()
model = get_primary_model()

if is_production():
    print("Running in production mode")
```

#### Validate Required Keys

```python
from config.config_loader import Config

# This will raise error if required keys are missing
Config.validate_required_keys()

# Or check silently
try:
    Config.validate_required_keys()
    print("✅ All required keys configured")
except ValueError as e:
    print(f"❌ Missing configuration: {e}")
```

#### View Full Configuration

```python
from config.config_loader import Config

# Print summary to console
Config.print_config_summary()

# Or get as dictionary
all_config = Config.get_all_config()
print(all_config)
```

#### View Configuration from Terminal

```bash
# Display full configuration summary
python config/config_loader.py

# Output:
# ======================================================================
# EMAIL GENERATOR CONFIGURATION SUMMARY
# ======================================================================
# 
# 📦 CORE LLM MODELS:
#   • Primary Model: gpt-4-turbo-preview
#   • Fallback Model: gpt-3.5-turbo
# 
# 🔑 ENVIRONMENT:
#   • App Environment: development
#   • Debug Mode: True
# 
# ... (more config details)
```

---

## ✅ Verify Configuration

### Test 1: Check Configuration Loads

```bash
python config/config_loader.py
```

✅ If successful: Shows configuration summary  
❌ If failed: Shows error message with missing keys

### Test 2: Validate Required Keys

```python
from config.config_loader import Config

Config.validate_required_keys()
print("✅ Configuration is valid!")
```

### Test 3: Run Full Project Validation

```bash
python validate_project.py
```

This validates:
- ✅ All dependencies installed
- ✅ Configuration files present
- ✅ Directory structure correct
- ✅ Environment variables set

### Test 4: Start Application

```bash
# Start Streamlit UI
streamlit run src/ui/streamlit_app.py

# Or run interactive mode
python main.py --interactive

# Or run tests
python main.py --test
```

---

## 🚨 Common Issues

### Issue 1: "OPENAI_API_KEY not found"

**Cause**: API key not in `.env` or environment

**Solution**:
```bash
# 1. Check if .env exists
ls -la .env

# 2. Check if key is set
grep "OPENAI_API_KEY" .env

# 3. Add if missing
echo "OPENAI_API_KEY=sk-your-key-here" >> .env

# 4. Verify
python config/config_loader.py
```

### Issue 2: "Invalid API key format"

**Cause**: Key format incorrect for provider

**Solution**: 
- OpenAI keys start with `sk-`
- Anthropic keys start with `sk-ant-`
- Check [API Keys and Variables Reference](API_KEYS_AND_VARIABLES.md) for format

### Issue 3: ".env file not loading"

**Cause**: File in wrong location or not readable

**Solution**:
```bash
# 1. Verify location (must be in project root)
ls -la EmailGeneratorApp/.env

# 2. Check permissions
chmod 600 .env

# 3. Try again
python config/config_loader.py
```

### Issue 4: "Configuration changes not taking effect"

**Cause**: Python cached old module

**Solution**:
```bash
# 1. Clear cache
find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null

# 2. Restart Python
python config/config_loader.py
```

### Issue 5: Accidentally committed .env to git

**Solution**:
```bash
# 1. Remove from git (but keep locally)
git rm --cached .env

# 2. Add to .gitignore (should already be there)
echo ".env" >> .gitignore

# 3. Commit the removal
git commit -m "Remove .env from tracking"

# 4. Verify
git log --oneline | head -5
```

---

## 📚 Related Documentation

- [API Keys and Variables Reference](API_KEYS_AND_VARIABLES.md) - Complete list of all configuration variables and API key setup
- [Configuration Usage Guide](CONFIGURATION_USAGE.md) - Code examples and implementation patterns
- [Deployment Guide](../deployment/AWS.md) - How to configure for production deployment

---

## 🎯 Next Steps

1. ✅ Copy `.env.example` to `.env`
2. ✅ Add your API keys (see [API Keys and Variables Reference](API_KEYS_AND_VARIABLES.md))
3. ✅ Run `python config/config_loader.py` to verify
4. ✅ Start the app: `streamlit run src/ui/streamlit_app.py`
5. ✅ Try generating your first email!

---

## ❓ Need Help?

- **Setup issues?** → See [Common Issues](#-common-issues)
- **Need API keys?** → See [API Keys and Variables Reference](API_KEYS_AND_VARIABLES.md)
- **Code examples?** → See [Configuration Usage Guide](CONFIGURATION_USAGE.md)
- **Deploying to AWS?** → See [Deployment Guide](../deployment/AWS.md)
