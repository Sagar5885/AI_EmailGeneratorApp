"""Tone Stylist Agent - Adjusts tone for email drafts."""
from typing import Dict, Any
from pydantic import BaseModel
from langchain.schema import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
import os


class ToneStyleResult(BaseModel):
    """Structured output for tone styling."""
    tone: str
    tone_description: str
    style_instructions: str
    example_phrases: list = []


class ToneStylistAgent:
    """Agent for applying tone styling to email content."""
    
    AVAILABLE_TONES = {
        "formal": "Professional, structured, respectful",
        "friendly": "Warm, approachable, conversational",
        "assertive": "Direct, confident, commanding",
        "apologetic": "Regretful, empathetic, constructive",
        "inspirational": "Motivating, positive, visionary",
        "casual": "Relaxed, informal, personable",
        "urgent": "Time-sensitive, compelling, action-oriented"
    }
    
    def __init__(self, model_name: str = "gpt-4-turbo-preview"):
        """Initialize the Tone Stylist Agent."""
        self.model_name = model_name
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=0.5,
            max_tokens=400,
            api_key=os.getenv("OPENAI_API_KEY")
        )
    
    def get_tone_instructions(self, tone: str) -> ToneStyleResult:
        """Get tone styling instructions."""
        
        if tone not in self.AVAILABLE_TONES:
            tone = "professional"
        
        description = self.AVAILABLE_TONES.get(
            tone,
            "Professional and balanced"
        )
        
        system_prompt = """You are a tone styling expert. Provide detailed 
instructions for writing in a specific tone, including:
1. Style instructions (2-3 sentences)
2. 3-4 example phrases that exemplify this tone

Respond in a structured format."""

        user_content = f"""Provide tone styling for: {tone}
Description: {description}

Give me style instructions and example phrases."""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_content)
        ]
        
        try:
            response = self.llm.invoke(messages)
            response_text = response.content
            
            # Parse response
            lines = response_text.split('\n')
            style_instructions = '\n'.join(
                [l for l in lines if l.strip()][:3]
            )
            example_phrases = [
                l.strip('- •* ') for l in lines
                if l.strip().startswith(('-', '•', '*'))
            ][:4]
            
            return ToneStyleResult(
                tone=tone,
                tone_description=description,
                style_instructions=style_instructions,
                example_phrases=example_phrases
            )
        except Exception as e:
            return ToneStyleResult(
                tone=tone,
                tone_description=description,
                style_instructions=f"Write in {tone} tone.",
                example_phrases=[],
            )
    
    def apply_tone(self, content: str, tone: str) -> str:
        """Apply tone styling to content."""
        
        tone_result = self.get_tone_instructions(tone)
        
        system_prompt = f"""You are an expert content stylist. 
Rewrite the provided content in a {tone} tone.

Style Instructions: {tone_result.style_instructions}

Maintain the original message but adjust the tone."""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Restyle this content:\n\n{content}")
        ]
        
        try:
            response = self.llm.invoke(messages)
            return response.content
        except Exception as e:
            return content
