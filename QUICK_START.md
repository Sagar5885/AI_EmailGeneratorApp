# Quick Start Guide - Email Generator App

## 🚀 5-Minute Setup

### Step 1: Clone and Setup (1 min)
```bash
cd /path/to/EmailGeneratorApp
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Configure API Keys (1 min)
```bash
# Edit .env file and add your keys
OPENAI_API_KEY=sk-your-key-here
COHERE_API_KEY=your-cohere-key-here
```

### Step 3: Run the App (1 min)
```bash
streamlit run src/ui/streamlit_app.py
```

Open browser to: `http://localhost:8501`

---

## 💻 Command Reference

### Development
```bash
# Run validation tests
python validate_project.py

# Run interactive mode
python main.py --interactive

# Run automated tests
python main.py --test
```

### Docker
```bash
# Build image
docker build -t email-generator .

# Run container
docker run -p 8501:8501 \
  -e OPENAI_API_KEY=sk-your-key \
  email-generator

# Or with docker-compose
docker-compose up
```

### Streamlit
```bash
# Run Streamlit app
streamlit run src/ui/streamlit_app.py

# Run with custom config
streamlit run src/ui/streamlit_app.py \
  --server.port 8080 \
  --server.headless true
```

---

## 🎯 First Steps

1. **Generate Your First Email**
   - Type "Request a meeting with Sarah Johnson" in the text area
   - Select "professional" tone
   - Click "Generate Email"

2. **Try Different Tones**
   - Same prompt with "friendly" tone
   - Same prompt with "urgent" tone
   - Notice the changes

3. **Export Your Email**
   - Click "Download as Text"
   - Email is saved to your computer

4. **Create a Profile**
   - Go to sidebar settings
   - Enter your user ID
   - Click "Create New Profile"

---

## 🔧 Configuration

### Environment Variables (.env)
```
OPENAI_API_KEY=sk-...              # Required
COHERE_API_KEY=...                 # Optional (fallback)
APP_ENV=development                # development|production
PRIMARY_MODEL=gpt-4-turbo-preview   # LLM to use
```

### Available Tones
```
professional, formal, friendly, assertive, 
casual, urgent, apologetic, inspirational
```

### Email Intents
```
outreach, follow_up, information, request,
invitation, feedback, congratulations, reminder
```

---

## 📊 Project Structure

```
src/
├── agents/              # 7 specialized agent modules
├── workflow/            # LangGraph orchestration
├── ui/                  # Streamlit interface
├── memory/              # User profile storage
└── integrations/        # LLM client wrappers
```

---

## 🐛 Troubleshooting

### "API key not found" error
- Check .env file exists
- Ensure OPENAI_API_KEY is set correctly
- Restart the app

### Port already in use
```bash
# Use different port
streamlit run src/ui/streamlit_app.py --server.port 8080
```

### Docker build fails
```bash
# Clear Docker cache
docker system prune -a

# Try building again
docker build -t email-generator .
```

### Memory error
```bash
# Increase Docker memory
docker run -m 2g -p 8501:8501 email-generator
```

---

## 📚 Next Steps

1. **Read the Full README.md** for comprehensive documentation
2. **Review DEPLOYMENT_GUIDE_AWS.md** for production deployment
3. **Check config/settings.py** for advanced configuration
4. **Explore src/agents/** to understand agent architecture
5. **Review tests with validate_project.py**

---

## 🎓 Learning Resources

- **LangGraph Documentation**: https://langchain-ai.github.io/langgraph/
- **Streamlit Documentation**: https://docs.streamlit.io/
- **OpenAI API Guide**: https://platform.openai.com/docs
- **Pydantic Validation**: https://docs.pydantic.dev/latest/

---

## ✨ Features Highlight

✅ Multi-agent AI pipeline (7 agents)
✅ Real-time email generation
✅ Multiple tone styles (7 tones)
✅ Intent detection
✅ User profile management
✅ Draft history tracking
✅ Model routing with fallback
✅ Quality scoring
✅ Export functionality
✅ Docker ready

---

## 🆘 Need Help?

1. Check README.md for detailed documentation
2. Review agent implementation in src/agents/
3. Check CloudWatch logs for deployment issues
4. Review DEPLOYMENT_GUIDE_AWS.md for AWS-specific help

---

**Happy Email Generating! 📧**
