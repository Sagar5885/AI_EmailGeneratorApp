"""LangGraph workflow orchestration for email generation."""
import os
import sys
from typing import Dict, Any, TypedDict, Optional

from dotenv import load_dotenv
from langgraph.graph import StateGraph, END

# Load environment variables from .env file
load_dotenv()

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from agents.input_parser_agent import InputParserAgent
from agents.intent_detection_agent import IntentDetectionAgent
from agents.tone_stylist_agent import ToneStylistAgent
from agents.draft_writer_agent import DraftWriterAgent
from agents.personalization_agent import PersonalizationAgent
from agents.review_agent import ReviewAgent
from agents.router_agent import RouterAgent


class EmailGenerationState(TypedDict):
    """State definition for email generation workflow."""
    
    # Input
    user_prompt: str
    tone: str
    recipient: Optional[str]
    
    # Processing
    input_validation: Dict[str, Any]
    detected_intent: Dict[str, Any]
    tone_instructions: Dict[str, Any]
    draft_email: Dict[str, Any]
    personalized_email: Dict[str, Any]
    review_result: Dict[str, Any]
    
    # Output
    final_email: Dict[str, Any]
    metadata: Dict[str, Any]


class EmailGenerationWorkflow:
    """Orchestrates the multi-agent email generation pipeline."""
    
    def __init__(self):
        """Initialize workflow with all agents."""
        self.input_parser = InputParserAgent()
        self.intent_detector = IntentDetectionAgent()
        self.tone_stylist = ToneStylistAgent()
        self.draft_writer = DraftWriterAgent()
        self.personalizer = PersonalizationAgent()
        self.reviewer = ReviewAgent()
        self.router = RouterAgent()
        
        self.graph = self._build_graph()
    
    def _build_graph(self):
        """Build the LangGraph workflow."""
        
        workflow = StateGraph(EmailGenerationState)
        
        # Add nodes
        workflow.add_node(
            "parse_input",
            self._parse_input_node
        )
        workflow.add_node(
            "detect_intent",
            self._detect_intent_node
        )
        workflow.add_node(
            "get_tone_instructions",
            self._tone_instructions_node
        )
        workflow.add_node(
            "write_draft",
            self._write_draft_node
        )
        workflow.add_node(
            "personalize",
            self._personalize_node
        )
        workflow.add_node(
            "review",
            self._review_node
        )
        workflow.add_node(
            "finalize",
            self._finalize_node
        )
        
        # Add edges
        workflow.set_entry_point("parse_input")
        workflow.add_edge("parse_input", "detect_intent")
        workflow.add_edge("detect_intent", "get_tone_instructions")
        workflow.add_edge("get_tone_instructions", "write_draft")
        workflow.add_edge("write_draft", "personalize")
        workflow.add_edge("personalize", "review")
        workflow.add_edge("review", "finalize")
        workflow.add_edge("finalize", END)
        
        return workflow.compile()
    
    def _parse_input_node(self, state: EmailGenerationState):
        """Parse and validate input."""
        result = self.input_parser.parse_input(
            user_prompt=state.get("user_prompt", ""),
            tone=state.get("tone", "professional"),
            recipient=state.get("recipient")
        )
        
        state["input_validation"] = result.dict()
        return state
    
    def _detect_intent_node(self, state: EmailGenerationState):
        """Detect email intent."""
        result = self.intent_detector.detect_intent(
            user_prompt=state.get("user_prompt", "")
        )
        
        state["detected_intent"] = result.dict()
        return state
    
    def _tone_instructions_node(self, state: EmailGenerationState):
        """Get tone styling instructions."""
        result = self.tone_stylist.get_tone_instructions(
            tone=state.get("tone", "professional")
        )
        
        state["tone_instructions"] = result.dict()
        return state
    
    def _write_draft_node(self, state: EmailGenerationState):
        """Generate email draft."""
        intent = state.get("detected_intent", {}).get("intent", "general")
        
        result = self.draft_writer.generate_draft(
            user_prompt=state.get("user_prompt", ""),
            intent=intent,
            tone=state.get("tone", "professional"),
            recipient=state.get("recipient"),
            constraints=state.get("input_validation", {}).get(
                "constraints",
                {}
            )
        )
        
        state["draft_email"] = result.dict()
        return state
    
    def _personalize_node(self, state: EmailGenerationState):
        """Personalize email content."""
        draft_content = state.get("draft_email", {})
        email_text = f"{draft_content.get('body', '')}"
        
        result = self.personalizer.personalize_content(
            email_content=email_text,
            user_profile={},
            recipient_profile={"name": state.get("recipient", "")}
        )
        
        state["personalized_email"] = result.dict()
        return state
    
    def _review_node(self, state: EmailGenerationState):
        """Review email quality."""
        draft = state.get("draft_email", {})
        email_text = f"{draft.get('greeting', '')}\n{draft.get('body', '')}"
        intent = state.get("detected_intent", {}).get("intent", "general")
        
        result = self.reviewer.review_email(
            email_content=email_text,
            tone=state.get("tone", "professional"),
            intent=intent
        )
        
        state["review_result"] = result.dict()
        return state
    
    def _finalize_node(self, state: EmailGenerationState):
        """Finalize the email."""
        draft = state.get("draft_email", {})
        
        # Build final email
        final_email = {
            "subject": draft.get("subject", ""),
            "greeting": draft.get("greeting", ""),
            "body": draft.get("body", ""),
            "closing": draft.get("closing", ""),
            "intent": state.get("detected_intent", {}).get("intent", ""),
            "tone": state.get("tone", "professional"),
            "quality_score": state.get(
                "review_result",
                {}
            ).get("quality_score", 0.0),
            "is_approved": state.get("review_result", {}).get(
                "is_approved",
                False
            )
        }
        
        state["final_email"] = final_email
        state["metadata"] = {
            "intent": state.get("detected_intent", {}).get("intent", ""),
            "tone": state.get("tone", "professional"),
            "recipient": state.get("recipient"),
            "quality_score": final_email.get("quality_score", 0.0)
        }
        
        return state
    
    def generate_email(
        self,
        user_prompt: str,
        tone: str = "professional",
        recipient: Optional[str] = None
    ) -> Dict[str, Any]:
        """Generate email using the complete workflow."""
        
        initial_state = {
            "user_prompt": user_prompt,
            "tone": tone,
            "recipient": recipient,
            "input_validation": {},
            "detected_intent": {},
            "tone_instructions": {},
            "draft_email": {},
            "personalized_email": {},
            "review_result": {},
            "final_email": {},
            "metadata": {}
        }
        
        # Run workflow
        result = self.graph.invoke(initial_state)
        
        return result.get("final_email", {})
