"""OpenAI client for GPT-4 model integration."""
import os
from typing import Optional
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from pydantic import BaseModel


class OpenAIClient(BaseModel):
    """OpenAI client wrapper for email generation."""
    
    model_name: str = "gpt-4-turbo-preview"
    temperature: float = 0.7
    max_tokens: int = 1024
    
    class Config:
        arbitrary_types_allowed = True
    
    @property
    def client(self) -> ChatOpenAI:
        """Initialize and return OpenAI client."""
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not set in environment variables")
        
        return ChatOpenAI(
            model=self.model_name,
            temperature=self.temperature,
            max_tokens=self.max_tokens,
            api_key=api_key
        )
    
    def generate_response(self, system_prompt: str, user_prompt: str) -> str:
        """Generate response from OpenAI."""
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        response = self.client.invoke(messages)
        return response.content
    
    def stream_response(self, system_prompt: str, user_prompt: str):
        """Stream response from OpenAI."""
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        return self.client.stream(messages)
