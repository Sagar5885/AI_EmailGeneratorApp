"""Draft Writer Agent - Generates email body text."""
from typing import Dict, Any, Optional
from pydantic import BaseModel
from langchain.schema import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
import os


class EmailDraftResult(BaseModel):
    """Structured output for email draft."""
    subject: str
    body: str
    greeting: str
    closing: str
    metadata: Dict[str, Any] = {}


class DraftWriterAgent:
    """Agent for generating email drafts."""
    
    def __init__(self, model_name: str = "gpt-4-turbo-preview"):
        """Initialize the Draft Writer Agent."""
        self.model_name = model_name
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=0.7,
            max_tokens=800,
            api_key=os.getenv("OPENAI_API_KEY")
        )
    
    def generate_draft(
        self,
        user_prompt: str,
        intent: str,
        tone: str = "professional",
        recipient: Optional[str] = None,
        constraints: Optional[Dict] = None
    ) -> EmailDraftResult:
        """Generate an email draft."""
        
        constraints = constraints or {}
        max_length = constraints.get("max_length", 500)
        
        system_prompt = f"""You are an expert email writer. Generate a complete, 
professional email with:
1. A concise subject line
2. An appropriate greeting
3. Well-structured body (keep under {max_length} words)
4. A professional closing

Intent: {intent}
Tone: {tone}
Recipient: {recipient if recipient else 'General'}

Format your response as:
SUBJECT: [subject line]
GREETING: [greeting]
BODY: [email body]
CLOSING: [closing signature]"""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Email request: {user_prompt}")
        ]
        
        try:
            response = self.llm.invoke(messages)
            response_text = response.content
            
            # Parse response
            draft_data = self._parse_draft(response_text)
            
            return EmailDraftResult(
                subject=draft_data.get("subject", ""),
                body=draft_data.get("body", ""),
                greeting=draft_data.get("greeting", ""),
                closing=draft_data.get("closing", ""),
                metadata={"intent": intent, "tone": tone}
            )
        except Exception as e:
            return EmailDraftResult(
                subject="Email Draft",
                body=response_text if hasattr(response, 'content') else "",
                greeting="Hello,",
                closing="Best regards",
                metadata={"error": str(e)}
            )
    
    def _parse_draft(self, response_text: str) -> Dict[str, str]:
        """Parse structured email draft from response."""
        
        result = {
            "subject": "",
            "greeting": "",
            "body": "",
            "closing": ""
        }
        
        lines = response_text.split('\n')
        current_section = None
        section_content = []
        
        for line in lines:
            lower_line = line.lower()
            if lower_line.startswith('subject:'):
                if current_section and section_content:
                    result[current_section] = '\n'.join(
                        section_content
                    ).strip()
                current_section = "subject"
                section_content = [line.replace('SUBJECT:', '').strip()]
            elif lower_line.startswith('greeting:'):
                if current_section and section_content:
                    result[current_section] = '\n'.join(
                        section_content
                    ).strip()
                current_section = "greeting"
                section_content = [line.replace('GREETING:', '').strip()]
            elif lower_line.startswith('body:'):
                if current_section and section_content:
                    result[current_section] = '\n'.join(
                        section_content
                    ).strip()
                current_section = "body"
                section_content = [line.replace('BODY:', '').strip()]
            elif lower_line.startswith('closing:'):
                if current_section and section_content:
                    result[current_section] = '\n'.join(
                        section_content
                    ).strip()
                current_section = "closing"
                section_content = [line.replace('CLOSING:', '').strip()]
            elif current_section and line.strip():
                section_content.append(line)
        
        # Add last section
        if current_section and section_content:
            result[current_section] = '\n'.join(section_content).strip()
        
        return result
