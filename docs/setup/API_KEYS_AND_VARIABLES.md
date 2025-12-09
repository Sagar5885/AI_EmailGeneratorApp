# API Keys & Variables Reference

Complete guide for obtaining API keys and complete reference of all environment variables.

## 📋 Table of Contents

- [API Keys (Step-by-Step)](#api-keys-setup)
- [Environment Variables Reference](#environment-variables-reference)
- [Configuration Examples](#configuration-examples)
- [Security Best Practices](#security-best-practices)

---

## 🔑 API Keys Setup

### Required APIs

#### OpenAI (Required for Core Functionality)

OpenAI provides GPT-4 and GPT-3.5 models for email generation.

**Step-by-Step**:
1. Visit https://platform.openai.com/api-keys
2. Sign up or log in with your OpenAI account
3. Click "Create new secret key"
4. Copy the key (you'll only see it once!)
5. Add it to your `.env` file:

```env
OPENAI_API_KEY=sk-your_actual_key_here
OPENAI_PRIMARY_MODEL=gpt-4-turbo-preview
OPENAI_FALLBACK_MODEL=gpt-3.5-turbo
```

**Pricing**:
- GPT-4: ~$0.03 per 1K input tokens, $0.06 per 1K output tokens
- GPT-3.5: ~$0.003 per 1K input tokens, $0.006 per 1K output tokens

**Required Permissions**:
- Create completions
- Create chat completions
- Create embeddings (optional)

**Verify Connection**:
```python
from openai import OpenAI

client = OpenAI(api_key="sk-your-key")
response = client.chat.completions.create(
    model="gpt-4-turbo-preview",
    messages=[{"role": "user", "content": "Hello"}]
)
print("✅ OpenAI connection successful")
```

---

### Optional APIs (Fallback & Monitoring)

#### LangChain/LangSmith (Recommended for Debugging)

Helps track and debug your LLM calls.

**Step-by-Step**:
1. Visit https://smith.langchain.com
2. Sign up or log in
3. Go to API keys section
4. Create a new key
5. Add to `.env`:

```env
LANGCHAIN_API_KEY=your_langchain_api_key_here
LANGSMITH_PROJECT=email-generator-project
LANGCHAIN_TRACING_V2=true
```

**Benefits**:
- ✅ Debug LLM calls in real-time
- ✅ Track token usage
- ✅ Identify performance bottlenecks
- ✅ Replay and test prompts

**Dashboard**: https://smith.langchain.com/projects

---

#### Anthropic Claude (Alternative/Fallback)

Claude provides an alternative to OpenAI for fallback or specific tasks.

**Step-by-Step**:
1. Visit https://console.anthropic.com
2. Sign up or log in
3. Go to API keys
4. Create a new key
5. Add to `.env`:

```env
ANTHROPIC_API_KEY=sk-ant-your_actual_key_here
ANTHROPIC_MODEL=claude-3-sonnet-20240229
```

**Available Models**:
- `claude-3-opus`: Most capable (slower, higher cost)
- `claude-3-sonnet`: Balanced (recommended)
- `claude-3-haiku`: Fastest (lower cost)

**Pricing**:
- Opus: ~$0.015/$0.075 per 1K tokens
- Sonnet: ~$0.003/$0.015 per 1K tokens
- Haiku: ~$0.00025/$0.00125 per 1K tokens

---

#### Cohere (Alternative Fallback)

Cohere provides Command model for email generation.

**Step-by-Step**:
1. Visit https://dashboard.cohere.com
2. Sign up or log in
3. Navigate to API keys
4. Generate a new key
5. Add to `.env`:

```env
COHERE_API_KEY=your_cohere_api_key_here
COHERE_MODEL=command-r
```

**Available Models**:
- `command-r`: Latest and most capable
- `command`: General purpose
- `command-light`: Smaller, faster

**Use Case**: Good for fallback when OpenAI is rate-limited

---

#### Google Gemini (Alternative)

Google's latest multimodal model.

**Step-by-Step**:
1. Visit https://aistudio.google.com/app/apikey
2. Sign in with Google account
3. Click "Create API key"
4. Add to `.env`:

```env
GOOGLE_API_KEY=your_google_api_key_here
GEMINI_MODEL=gemini-pro
```

**Features**:
- Free tier available (limited usage)
- Multimodal capabilities
- Competitive pricing

---

#### SerpAPI (Web Search Context)

For searching the web to gather context for emails.

**Step-by-Step**:
1. Visit https://serpapi.com
2. Sign up
3. Get API key from dashboard
4. Add to `.env`:

```env
SERPAPI_API_KEY=your_serpapi_api_key_here
```

**Use Cases**:
- Research company information
- Look up recipient details
- Gather industry context

---

### Deployment APIs

#### AWS Configuration (For Deployment)

Required for deploying to AWS.

**Step-by-Step**:
1. Log in to AWS Management Console
2. Go to IAM (Identity and Access Management)
3. Create a new user or use existing one
4. Create access keys (Access Key ID + Secret Access Key)
5. Add to `.env`:

```env
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE
AWS_SECRET_ACCESS_KEY=your_secret_access_key_here

# S3 Configuration
AWS_S3_BUCKET=email-generator-app
AWS_S3_PREFIX=user-data/

# CloudWatch
AWS_CLOUDWATCH_LOG_GROUP=/aws/ecs/email-generator
AWS_CLOUDWATCH_LOG_STREAM=email-generation-logs
```

**Required IAM Permissions**:
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ecr:*",
        "ecs:*",
        "s3:*",
        "logs:*",
        "cloudwatch:*"
      ],
      "Resource": "*"
    }
  ]
}
```

---

## 📊 Environment Variables Reference

### API Keys

| Variable | Required | Description | Example |
|----------|----------|-------------|---------|
| `OPENAI_API_KEY` | ✅ Yes | OpenAI API key | `sk-...` |
| `ANTHROPIC_API_KEY` | ⚠️ Optional | Anthropic Claude key | `sk-ant-...` |
| `COHERE_API_KEY` | ⚠️ Optional | Cohere API key | `co-...` |
| `GOOGLE_API_KEY` | ⚠️ Optional | Google Gemini key | `AIzaSy...` |
| `SERPAPI_API_KEY` | ⚠️ Optional | SerpAPI key | `...` |
| `LANGSMITH_API_KEY` | ⚠️ Optional | LangSmith API key | `ls_...` |

### Model Configuration

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `PRIMARY_MODEL` | String | `gpt-4-turbo-preview` | Primary LLM model |
| `FALLBACK_MODEL` | String | `gpt-3.5-turbo` | Fallback model |
| `OPENAI_PRIMARY_MODEL` | String | `gpt-4-turbo-preview` | OpenAI primary |
| `OPENAI_FALLBACK_MODEL` | String | `gpt-3.5-turbo` | OpenAI fallback |
| `ANTHROPIC_MODEL` | String | `claude-3-sonnet-20240229` | Claude model |
| `COHERE_MODEL` | String | `command-r` | Cohere model |
| `GEMINI_MODEL` | String | `gemini-pro` | Gemini model |

### Temperature Settings (0-1)

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `TEMPERATURE_STRICT` | Float | `0.3` | Precise, deterministic |
| `TEMPERATURE_BALANCED` | Float | `0.5` | Balanced |
| `TEMPERATURE_CREATIVE` | Float | `0.7` | Creative, varied |

### Per-Agent Temperature

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `AGENT_INPUT_PARSER_TEMPERATURE` | Float | `0.3` | Input parser (precise) |
| `AGENT_INTENT_DETECTOR_TEMPERATURE` | Float | `0.3` | Intent detection (precise) |
| `AGENT_TONE_STYLIST_TEMPERATURE` | Float | `0.5` | Tone styling (balanced) |
| `AGENT_DRAFT_WRITER_TEMPERATURE` | Float | `0.7` | Draft writing (creative) |
| `AGENT_PERSONALIZER_TEMPERATURE` | Float | `0.6` | Personalization |
| `AGENT_REVIEWER_TEMPERATURE` | Float | `0.3` | Review (precise) |
| `AGENT_ROUTER_TEMPERATURE` | Float | `0.2` | Routing (precise) |

### Token Limits

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `MAX_TOKENS_DEFAULT` | Integer | `1024` | General responses |
| `MAX_TOKENS_DRAFT` | Integer | `800` | Email drafts |
| `MAX_TOKENS_REVIEW` | Integer | `500` | Review responses |

### Feature Flags

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `ENABLE_MCP_ROUTING` | Boolean | `true` | Enable MCP routing |
| `ENABLE_FALLBACK` | Boolean | `true` | Enable fallback models |
| `ENABLE_MEMORY` | Boolean | `true` | Enable user memory |
| `ENABLE_PERSONALIZATION` | Boolean | `true` | Enable personalization |
| `ENABLE_LOGGING` | Boolean | `true` | Enable logging |
| `ENABLE_ANALYTICS` | Boolean | `true` | Enable analytics |
| `ENABLE_CACHE` | Boolean | `true` | Enable caching |

### Application Configuration

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `APP_NAME` | String | `Email Generator` | Application name |
| `APP_ENV` | String | `development` | Environment (dev/staging/prod) |
| `DEBUG_MODE` | Boolean | `true` | Debug mode |

### Storage Paths

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `USER_PROFILES_PATH` | String | `src/memory/user_profiles.json` | User profiles file |
| `ROUTING_MEMORY_PATH` | String | `src/memory/routing_memory.json` | Routing stats file |
| `TONE_SAMPLES_PATH` | String | `data/tone_samples` | Tone samples directory |
| `LOG_FILE` | String | `logs/email_generator.log` | Log file path |

### Streamlit Configuration

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `STREAMLIT_THEME` | String | `light` | Theme (light/dark) |
| `STREAMLIT_PAGE_WIDTH` | Integer | `1400` | Page width |
| `STREAMLIT_SERVER_PORT` | Integer | `8501` | Server port |
| `STREAMLIT_SERVER_ADDRESS` | String | `0.0.0.0` | Server address |
| `STREAMLIT_SERVER_HEADLESS` | Boolean | `false` | Headless mode |

### Logging Configuration

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `LOG_LEVEL` | String | `INFO` | Log level (DEBUG/INFO/WARNING/ERROR) |
| `LOG_FORMAT` | String | `json` | Format (json/text) |

### AWS Configuration

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `AWS_REGION` | String | `us-east-1` | AWS region |
| `AWS_ACCESS_KEY_ID` | String | - | AWS access key |
| `AWS_SECRET_ACCESS_KEY` | String | - | AWS secret key |
| `AWS_S3_BUCKET` | String | `email-generator-app` | S3 bucket |
| `AWS_S3_PREFIX` | String | `user-data/` | S3 prefix |
| `AWS_CLOUDWATCH_LOG_GROUP` | String | `/aws/ecs/email-generator` | CloudWatch group |
| `AWS_CLOUDWATCH_LOG_STREAM` | String | `email-generation-logs` | CloudWatch stream |

### Email Service (Optional)

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `SMTP_SERVER` | String | `smtp.gmail.com` | SMTP server |
| `SMTP_PORT` | Integer | `587` | SMTP port |
| `SMTP_USERNAME` | String | - | Email username |
| `SMTP_PASSWORD` | String | - | Email password |
| `SENDGRID_API_KEY` | String | - | SendGrid API key |
| `SENDGRID_FROM_EMAIL` | String | `noreply@emailgenerator.com` | From email |

### Monitoring & Analytics

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `SENTRY_DSN` | String | - | Sentry error tracking |
| `DATADOG_API_KEY` | String | - | DataDog API key |
| `DATADOG_APP_KEY` | String | - | DataDog app key |

### Security & Authentication

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `JWT_SECRET` | String | - | JWT signing secret |
| `GOOGLE_OAUTH_CLIENT_ID` | String | - | Google OAuth client ID |
| `GOOGLE_OAUTH_CLIENT_SECRET` | String | - | Google OAuth client secret |

### Rate Limiting & Timeout

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `RATE_LIMIT_REQUESTS` | Integer | `100` | Requests allowed |
| `RATE_LIMIT_PERIOD` | Integer | `3600` | Period in seconds |
| `API_TIMEOUT` | Integer | `30` | Timeout in seconds |

### Caching

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `CACHE_TTL` | Integer | `3600` | Cache TTL in seconds |
| `CACHE_TYPE` | String | `simple` | Cache type (simple/redis/memcached) |

### Email Configuration

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `AVAILABLE_TONES` | CSV | `formal,friendly,assertive,apologetic,inspirational,casual,urgent` | Available tones |
| `EMAIL_INTENTS` | CSV | `outreach,follow_up,apology,information,invitation,request,feedback,congratulations,reminder,negotiation` | Email intents |

### LangChain Tracing

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `LANGCHAIN_TRACING_V2` | Boolean | `true` | Enable LangChain tracing v2 |
| `LANGCHAIN_ENDPOINT` | String | `https://api.smith.langchain.com` | LangChain endpoint |
| `LANGSMITH_PROJECT` | String | `email-generator-project` | LangSmith project |

---

## 📋 Configuration Examples

### Minimal Configuration (Development)

```env
OPENAI_API_KEY=sk-your_key_here
APP_ENV=development
DEBUG_MODE=true
```

### Standard Configuration (Development)

```env
# Required
OPENAI_API_KEY=sk-your_key_here

# Recommended
LANGCHAIN_API_KEY=your_key_here
LANGSMITH_PROJECT=email-generator-project

# Optional fallbacks
COHERE_API_KEY=your_key_here
ANTHROPIC_API_KEY=sk-ant-your_key_here

# App settings
APP_ENV=development
DEBUG_MODE=true
```

### Production Configuration

```env
# Core LLMs
OPENAI_API_KEY=sk-your_key_here
ANTHROPIC_API_KEY=sk-ant-your_key_here
COHERE_API_KEY=your_key_here

# Monitoring
LANGCHAIN_API_KEY=your_key_here
SENTRY_DSN=your_dsn_here
DATADOG_API_KEY=your_key_here

# AWS
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your_key_here
AWS_SECRET_ACCESS_KEY=your_secret_here
AWS_S3_BUCKET=email-generator-prod
AWS_CLOUDWATCH_LOG_GROUP=/aws/ecs/email-generator-prod

# App
APP_ENV=production
DEBUG_MODE=false
LOG_LEVEL=WARNING

# Security
JWT_SECRET=your_very_secure_secret_here
RATE_LIMIT_REQUESTS=1000

# Performance
ENABLE_CACHE=true
CACHE_TYPE=redis
```

---

## 🔐 Security Best Practices

### ✅ DO

- ✅ Use different keys for different environments
- ✅ Rotate keys regularly (monthly recommended)
- ✅ Use AWS Secrets Manager in production
- ✅ Use environment variables on servers
- ✅ Enable API key restrictions in provider dashboards
- ✅ Monitor API usage for unusual activity
- ✅ Store `.env` in `.gitignore`
- ✅ Use strong JWT secrets (32+ characters)

### ❌ DON'T

- ❌ Commit `.env` file to git
- ❌ Share API keys via email or chat
- ❌ Use same key for dev and production
- ❌ Log API keys in application logs
- ❌ Use placeholder values in commits
- ❌ Push `.env` to public repositories
- ❌ Use weak JWT secrets

### Production Deployment

Use AWS Secrets Manager:

```bash
# Store secret
aws secretsmanager create-secret \
  --name email-generator/openai \
  --secret-string '{"api_key":"sk-..."}'

# Retrieve in code
import json
import boto3

client = boto3.client('secretsmanager')
secret = client.get_secret_value(SecretId='email-generator/openai')
api_key = json.loads(secret['SecretString'])['api_key']
```

---

## ❓ Troubleshooting

### "API key not found"
```bash
# Check if .env exists
ls -la .env

# Check if key is set
grep "OPENAI_API_KEY" .env
```

### "Invalid API key format"
Verify key format matches provider:
- OpenAI: starts with `sk-`
- Anthropic: starts with `sk-ant-`
- Cohere: usually `co-`

### "Rate limited"
Use fallback model or reduce request frequency

### "Module not found: dotenv"
```bash
pip install python-dotenv
```

---

## 📞 Support

- **API Key Issues?** → Check provider dashboard
- **Configuration Issues?** → See CONFIGURATION_SETUP.md
- **Usage Examples?** → See CONFIGURATION_USAGE.md
- **Deployment?** → See ../deployment/AWS.md
