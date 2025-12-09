"""User profile memory management system."""
import json
import os
from typing import Dict, Any, Optional, List
from datetime import datetime


class UserProfileManager:
    """Manages user profiles and preferences."""
    
    def __init__(self, storage_path: str = "user_profiles.json"):
        """Initialize profile manager."""
        self.storage_path = storage_path
        self.profiles = self._load_profiles()
    
    def create_profile(self, user_id: str, data: Dict[str, Any]) -> Dict:
        """Create a new user profile."""
        profile = {
            "user_id": user_id,
            "name": data.get("name", ""),
            "company": data.get("company", ""),
            "preferred_tone": data.get("preferred_tone", "professional"),
            "email_style": data.get("email_style", "formal"),
            "common_recipients": data.get("common_recipients", []),
            "drafted_emails": [],
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        
        self.profiles[user_id] = profile
        self._save_profiles()
        return profile
    
    def get_profile(self, user_id: str) -> Optional[Dict]:
        """Get user profile."""
        return self.profiles.get(user_id)
    
    def update_profile(
        self,
        user_id: str,
        data: Dict[str, Any]
    ) -> Optional[Dict]:
        """Update user profile."""
        if user_id not in self.profiles:
            return None
        
        profile = self.profiles[user_id]
        for key, value in data.items():
            if key != "user_id":
                profile[key] = value
        
        profile["updated_at"] = datetime.now().isoformat()
        self._save_profiles()
        return profile
    
    def add_draft_to_history(
        self,
        user_id: str,
        draft: Dict[str, Any]
    ) -> None:
        """Add draft to user's history."""
        if user_id not in self.profiles:
            self.create_profile(user_id, {"name": user_id})
        
        profile = self.profiles[user_id]
        draft_entry = {
            "subject": draft.get("subject", ""),
            "recipient": draft.get("recipient", ""),
            "intent": draft.get("intent", ""),
            "tone": draft.get("tone", ""),
            "created_at": datetime.now().isoformat()
        }
        
        if "drafted_emails" not in profile:
            profile["drafted_emails"] = []
        
        profile["drafted_emails"].append(draft_entry)
        
        # Keep only last 50 drafts
        if len(profile["drafted_emails"]) > 50:
            profile["drafted_emails"] = profile["drafted_emails"][-50:]
        
        self._save_profiles()
    
    def get_profile_summary(self, user_id: str) -> Optional[Dict]:
        """Get profile summary for personalization."""
        profile = self.get_profile(user_id)
        if not profile:
            return None
        
        return {
            "name": profile.get("name", ""),
            "company": profile.get("company", ""),
            "preferred_tone": profile.get("preferred_tone", ""),
            "email_count": len(profile.get("drafted_emails", []))
        }
    
    def get_similar_drafts(
        self,
        user_id: str,
        intent: str,
        limit: int = 5
    ) -> List[Dict]:
        """Get similar drafts from history."""
        profile = self.get_profile(user_id)
        if not profile:
            return []
        
        drafts = profile.get("drafted_emails", [])
        matching = [d for d in drafts if d.get("intent") == intent]
        
        return matching[-limit:]
    
    def _load_profiles(self) -> Dict[str, Dict]:
        """Load profiles from storage."""
        if os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, 'r') as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}
    
    def _save_profiles(self) -> None:
        """Save profiles to storage."""
        try:
            with open(self.storage_path, 'w') as f:
                json.dump(self.profiles, f, indent=2)
        except Exception:
            pass
    
    def delete_profile(self, user_id: str) -> bool:
        """Delete user profile."""
        if user_id in self.profiles:
            del self.profiles[user_id]
            self._save_profiles()
            return True
        return False
    
    def list_profiles(self) -> List[str]:
        """List all user IDs."""
        return list(self.profiles.keys())
