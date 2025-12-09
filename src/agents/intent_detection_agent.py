"""Intent Detection Agent - Classifies email intent."""
from typing import Dict, Any
from pydantic import BaseModel
from langchain.schema import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
import json
import os


class IntentDetectionResult(BaseModel):
    """Structured output for intent detection."""
    intent: str
    confidence: float
    category: str
    metadata: Dict[str, Any] = {}


class IntentDetectionAgent:
    """Agent for detecting and classifying email intent."""
    
    VALID_INTENTS = [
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
    
    def __init__(self, model_name: str = "gpt-4-turbo-preview"):
        """Initialize the Intent Detection Agent."""
        self.model_name = model_name
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=0.3,
            max_tokens=300,
            api_key=os.getenv("OPENAI_API_KEY")
        )
    
    def detect_intent(self, user_prompt: str) -> IntentDetectionResult:
        """Detect the intent of the email request."""
        
        system_prompt = f"""You are an email intent classifier. Analyze the email request and 
classify it into one of these categories:
{', '.join(self.VALID_INTENTS)}

Respond in JSON format with:
- intent: the classified intent
- confidence: float between 0 and 1
- category: primary or secondary classification
- metadata: any additional context"""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Classify this email intent: {user_prompt}")
        ]
        
        try:
            response = self.llm.invoke(messages)
            response_text = response.content
            
            # Extract JSON
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                json_str = response_text[json_start:json_end]
                parsed = json.loads(json_str)
            else:
                parsed = {
                    "intent": "information",
                    "confidence": 0.5,
                    "category": "general",
                    "metadata": {}
                }
            
            return IntentDetectionResult(
                intent=parsed.get("intent", "information"),
                confidence=float(parsed.get("confidence", 0.5)),
                category=parsed.get("category", "general"),
                metadata=parsed.get("metadata", {})
            )
        except ValueError as e:
            return IntentDetectionResult(
                intent="information",
                confidence=0.5,
                category="general",
                metadata={"error": str(e)}
            )
