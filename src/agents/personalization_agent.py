"""Personalization Agent - Injects user profile data."""
from typing import Dict, Any, Optional
from pydantic import BaseModel
from langchain.schema import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
import os
import json


class PersonalizationResult(BaseModel):
    """Structured output for personalized content."""
    personalized_content: str
    personalization_elements: Dict[str, Any] = {}
    metadata: Dict[str, Any] = {}


class PersonalizationAgent:
    """Agent for personalizing email content."""
    
    def __init__(self, model_name: str = "gpt-4-turbo-preview"):
        """Initialize the Personalization Agent."""
        self.model_name = model_name
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=0.6,
            max_tokens=600,
            api_key=os.getenv("OPENAI_API_KEY")
        )
    
    def personalize_content(
        self,
        email_content: str,
        user_profile: Optional[Dict[str, Any]] = None,
        recipient_profile: Optional[Dict[str, Any]] = None
    ) -> PersonalizationResult:
        """Personalize email content using profiles."""
        
        user_profile = user_profile or {}
        recipient_profile = recipient_profile or {}
        
        system_prompt = """You are an expert in personalizing emails. 
Enhance the provided email by:
1. Injecting relevant personal details
2. Adding contextual references
3. Maintaining authenticity and tone
4. Making it feel more genuine

Use the provided profiles to create personalized touches."""

        profile_context = f"""
User Profile:
{json.dumps(user_profile, indent=2)}

Recipient Profile:
{json.dumps(recipient_profile, indent=2)}

Email to personalize:
{email_content}"""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=profile_context)
        ]
        
        try:
            response = self.llm.invoke(messages)
            personalized = response.content
            
            return PersonalizationResult(
                personalized_content=personalized,
                personalization_elements={
                    "user_name": user_profile.get("name", ""),
                    "recipient_name": recipient_profile.get("name", ""),
                    "company": user_profile.get("company", ""),
                    "tone": user_profile.get("tone", "")
                },
                metadata={
                    "user_profile_used": bool(user_profile),
                    "recipient_profile_used": bool(recipient_profile)
                }
            )
        except Exception as e:
            return PersonalizationResult(
                personalized_content=email_content,
                personalization_elements={},
                metadata={"error": str(e)}
            )
    
    def inject_context(
        self,
        content: str,
        context_data: Dict[str, Any]
    ) -> str:
        """Inject contextual data into email."""
        
        system_prompt = """You are an expert at contextualizing emails. 
Take the email and inject the following context naturally:
- Reference previous interactions if relevant
- Include specific details that show you're informed
- Maintain the original tone and structure"""

        context_text = f"""Context to include:
{json.dumps(context_data, indent=2)}

Email:
{content}"""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=context_text)
        ]
        
        try:
            response = self.llm.invoke(messages)
            return response.content
        except Exception as e:
            return content
