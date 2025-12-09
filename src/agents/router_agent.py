"""Router Agent - Manages fallback flow and memory routing."""
from typing import Dict, Any, Optional
from pydantic import BaseModel
from datetime import datetime
import json
import os


class RoutingDecision(BaseModel):
    """Structured output for routing decision."""
    primary_model: str
    fallback_model: Optional[str] = None
    retry_count: int = 0
    confidence: float = 0.9
    metadata: Dict[str, Any] = {}


class RouterAgent:
    """Agent for managing model routing and fallback logic."""
    
    AVAILABLE_MODELS = {
        "gpt-4": "OpenAI GPT-4 (primary)",
        "gpt-3.5-turbo": "OpenAI GPT-3.5 (fast)",
        "claude-3": "Anthropic Claude 3 (fallback)",
        "cohere-command": "Cohere Command (fallback)"
    }
    
    def __init__(self, memory_file: str = "routing_memory.json"):
        """Initialize the Router Agent."""
        self.memory_file = memory_file
        self.routing_history = self._load_memory()
    
    def decide_routing(
        self,
        task_type: str,
        complexity: str = "medium",
        user_preference: Optional[str] = None
    ) -> RoutingDecision:
        """Decide which model to route to."""
        
        # Default routing based on complexity
        if complexity == "high":
            primary = "gpt-4"
            fallback = "claude-3"
        elif complexity == "low":
            primary = "gpt-3.5-turbo"
            fallback = "gpt-4"
        else:
            primary = "gpt-4-turbo-preview"
            fallback = "gpt-3.5-turbo"
        
        # Override with user preference if available
        if user_preference and user_preference in self.AVAILABLE_MODELS:
            primary = user_preference
        
        return RoutingDecision(
            primary_model=primary,
            fallback_model=fallback,
            confidence=0.95,
            metadata={
                "task_type": task_type,
                "complexity": complexity,
                "timestamp": datetime.now().isoformat()
            }
        )
    
    def handle_fallback(
        self,
        original_model: str,
        error_message: str
    ) -> RoutingDecision:
        """Handle fallback when primary model fails."""
        
        fallback_map = {
            "gpt-4": "gpt-3.5-turbo",
            "gpt-3.5-turbo": "claude-3",
            "claude-3": "cohere-command",
            "cohere-command": "gpt-3.5-turbo"
        }
        
        fallback_model = fallback_map.get(
            original_model,
            "gpt-3.5-turbo"
        )
        
        return RoutingDecision(
            primary_model=fallback_model,
            fallback_model="cohere-command",
            retry_count=1,
            confidence=0.7,
            metadata={
                "original_model": original_model,
                "error": error_message,
                "timestamp": datetime.now().isoformat()
            }
        )
    
    def log_routing_decision(
        self,
        decision: RoutingDecision,
        success: bool,
        duration: float = 0.0
    ) -> None:
        """Log routing decision to memory."""
        
        log_entry = {
            "model": decision.primary_model,
            "success": success,
            "duration": duration,
            "timestamp": datetime.now().isoformat(),
            "confidence": decision.confidence,
            "metadata": decision.metadata
        }
        
        self.routing_history.append(log_entry)
        self._save_memory()
    
    def get_model_stats(self) -> Dict[str, Any]:
        """Get statistics about model performance."""
        
        stats = {}
        for entry in self.routing_history:
            model = entry.get("model", "unknown")
            if model not in stats:
                stats[model] = {
                    "total_calls": 0,
                    "successful": 0,
                    "avg_duration": 0,
                    "success_rate": 0
                }
            
            stats[model]["total_calls"] += 1
            if entry.get("success"):
                stats[model]["successful"] += 1
            
            stats[model]["avg_duration"] = (
                stats[model]["avg_duration"] +
                entry.get("duration", 0)
            ) / stats[model]["total_calls"]
        
        # Calculate success rates
        for model in stats:
            if stats[model]["total_calls"] > 0:
                stats[model]["success_rate"] = (
                    stats[model]["successful"] /
                    stats[model]["total_calls"]
                )
        
        return stats
    
    def _load_memory(self) -> list:
        """Load routing history from file."""
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, 'r') as f:
                    return json.load(f)
            except Exception:
                return []
        return []
    
    def _save_memory(self) -> None:
        """Save routing history to file."""
        try:
            with open(self.memory_file, 'w') as f:
                json.dump(self.routing_history, f, indent=2)
        except Exception:
            pass
