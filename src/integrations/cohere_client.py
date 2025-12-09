"""Cohere client for multi-language model integration."""
import os
from typing import Optional
from pydantic import BaseModel


class CohereClient(BaseModel):
    """Cohere client wrapper for email generation fallback."""
    
    model_name: str = "command-r"
    temperature: float = 0.7
    max_tokens: int = 1024
    
    class Config:
        arbitrary_types_allowed = True
    
    @property
    def api_key(self) -> str:
        """Get API key from environment."""
        api_key = os.getenv("COHERE_API_KEY")
        if not api_key:
            raise ValueError("COHERE_API_KEY not set in environment variables")
        return api_key
    
    def generate_response(self, system_prompt: str, user_prompt: str) -> str:
        """Generate response from Cohere."""
        try:
            import cohere
            client = cohere.ClientV2(api_key=self.api_key)
            
            full_prompt = f"{system_prompt}\n\n{user_prompt}"
            response = client.generate(
                model=self.model_name,
                prompt=full_prompt,
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )
            return response.generations[0].text if response.generations else ""
        except Exception as e:
            raise RuntimeError(f"Cohere API error: {str(e)}")
    
    def stream_response(self, system_prompt: str, user_prompt: str):
        """Stream response from Cohere."""
        try:
            import cohere
            client = cohere.ClientV2(api_key=self.api_key)
            
            full_prompt = f"{system_prompt}\n\n{user_prompt}"
            stream = client.generate(
                model=self.model_name,
                prompt=full_prompt,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                stream=True
            )
            return stream
        except Exception as e:
            raise RuntimeError(f"Cohere API error: {str(e)}")
