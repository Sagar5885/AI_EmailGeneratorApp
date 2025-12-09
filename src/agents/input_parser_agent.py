"""Input Parser Agent - Validates prompt, extracts intent, recipient, tone, constraints."""
from typing import Dict, Any, Optional
from pydantic import BaseModel, Field
from langchain.schema import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
import json
import os


class InputValidationResult(BaseModel):
    """Structured output for input validation."""
    is_valid: bool
    user_prompt: str
    recipient: Optional[str] = None
    tone: str = "professional"
    language: str = "english"
    constraints: Dict[str, Any] = Field(default_factory=dict)
    errors: list = Field(default_factory=list)


class InputParserAgent:
    """Agent for validating and parsing user input."""
    
    def __init__(self, model_name: str = "gpt-4-turbo-preview"):
        """Initialize the Input Parser Agent."""
        self.model_name = model_name
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=0.3,
            max_tokens=500,
            api_key=os.getenv("OPENAI_API_KEY")
        )
    
    def parse_input(self, user_prompt: str, tone: str = "professional", 
                   recipient: Optional[str] = None) -> InputValidationResult:
        """Parse and validate user input."""
        
        system_prompt = """You are an expert email input validator. Analyze the user's request and extract:
1. Whether the prompt is valid for email generation
2. The recipient (if mentioned)
3. The tone (confirm or adjust from suggestions)
4. Any constraints (max length, must include, must avoid, etc.)

Respond in JSON format with keys: is_valid, recipient, tone, constraints, errors"""

        user_content = f"""Parse this email request:
Prompt: {user_prompt}
Suggested Tone: {tone}
Recipient: {recipient if recipient else "Not specified"}

Extract structured information for email generation."""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_content)
        ]
        
        try:
            response = self.llm.invoke(messages)
            response_text = response.content
            
            # Try to extract JSON from response
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                json_str = response_text[json_start:json_end]
                parsed = json.loads(json_str)
            else:
                parsed = {
                    "is_valid": True,
                    "recipient": recipient,
                    "tone": tone,
                    "constraints": {},
                    "errors": []
                }
            
            return InputValidationResult(
                is_valid=parsed.get("is_valid", True),
                user_prompt=user_prompt,
                recipient=parsed.get("recipient", recipient),
                tone=parsed.get("tone", tone),
                language=parsed.get("language", "english"),
                constraints=parsed.get("constraints", {}),
                errors=parsed.get("errors", [])
            )
        except Exception as e:
            return InputValidationResult(
                is_valid=False,
                user_prompt=user_prompt,
                recipient=recipient,
                tone=tone,
                errors=[f"Parsing error: {str(e)}"]
            )
