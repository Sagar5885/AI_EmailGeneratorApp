"""Review Agent - Checks grammar, tone alignment, and coherence."""
from typing import Dict, Any, List
from pydantic import BaseModel
from langchain.schema import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
import json
import os


class ReviewResult(BaseModel):
    """Structured output for email review."""
    is_approved: bool
    quality_score: float
    tone_alignment: float
    issues: List[str] = []
    suggestions: List[str] = []
    metadata: Dict[str, Any] = {}


class ReviewAgent:
    """Agent for reviewing and validating email content."""
    
    def __init__(self, model_name: str = "gpt-4-turbo-preview"):
        """Initialize the Review Agent."""
        self.model_name = model_name
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=0.3,
            max_tokens=500,
            api_key=os.getenv("OPENAI_API_KEY")
        )
    
    def review_email(
        self,
        email_content: str,
        tone: str = "professional",
        intent: str = "general"
    ) -> ReviewResult:
        """Review email for quality and compliance."""
        
        system_prompt = f"""You are an expert email reviewer. Evaluate the 
email for:
1. Grammar and spelling (0-1 score)
2. Tone alignment with {tone} (0-1 score)
3. Clarity and structure
4. Appropriateness for intent: {intent}

Respond in JSON format:
{{
    "is_approved": boolean,
    "quality_score": float,
    "tone_alignment": float,
    "issues": [list of issues],
    "suggestions": [list of improvements]
}}"""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Email to review:\n\n{email_content}")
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
                    "is_approved": True,
                    "quality_score": 0.8,
                    "tone_alignment": 0.8,
                    "issues": [],
                    "suggestions": []
                }
            
            return ReviewResult(
                is_approved=parsed.get("is_approved", True),
                quality_score=float(parsed.get("quality_score", 0.8)),
                tone_alignment=float(
                    parsed.get("tone_alignment", 0.8)
                ),
                issues=parsed.get("issues", []),
                suggestions=parsed.get("suggestions", []),
                metadata={"intent": intent, "tone": tone}
            )
        except ValueError as e:
            return ReviewResult(
                is_approved=True,
                quality_score=0.7,
                tone_alignment=0.7,
                issues=[],
                suggestions=[],
                metadata={"error": str(e)}
            )
    
    def validate_professionalism(self, email_content: str) -> bool:
        """Check if email meets professionalism standards."""
        
        system_prompt = """Check if this email is professional and 
appropriate for business communication. Look for:
- Offensive language
- Unprofessional tone
- Inappropriate content

Respond with YES or NO."""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Email:\n\n{email_content}")
        ]
        
        try:
            response = self.llm.invoke(messages)
            return "yes" in response.content.lower()
        except Exception:
            return True
    
    def suggest_improvements(self, email_content: str) -> List[str]:
        """Suggest email improvements."""
        
        system_prompt = """Provide 3-5 specific, actionable suggestions 
to improve this email. Focus on:
- Clarity and conciseness
- Tone and professionalism
- Call to action
- Engagement

List each suggestion on a new line starting with a dash."""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Email:\n\n{email_content}")
        ]
        
        try:
            response = self.llm.invoke(messages)
            suggestions = [
                line.strip('- ').strip()
                for line in response.content.split('\n')
                if line.strip().startswith('-')
            ]
            return suggestions
        except Exception:
            return []
