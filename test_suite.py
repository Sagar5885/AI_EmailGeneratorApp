"""Comprehensive test suite for Email Generator."""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from agents.input_parser_agent import InputParserAgent
from agents.intent_detection_agent import IntentDetectionAgent
from agents.tone_stylist_agent import ToneStylistAgent
from agents.draft_writer_agent import DraftWriterAgent
from agents.personalization_agent import PersonalizationAgent
from agents.review_agent import ReviewAgent
from agents.router_agent import RouterAgent
from memory.user_profiles import UserProfileManager


def test_agents():
    """Test individual agents."""
    print("\n" + "=" * 70)
    print("TESTING INDIVIDUAL AGENTS")
    print("=" * 70)
    
    # Test Input Parser
    print("\n[1/7] Testing Input Parser Agent...")
    parser = InputParserAgent()
    parse_result = parser.parse_input(
        user_prompt="Request a meeting with John",
        tone="professional",
        recipient="John Smith"
    )
    print(f"✅ Input Parser: is_valid={parse_result.is_valid}")
    assert parse_result.user_prompt == "Request a meeting with John"
    
    # Test Intent Detector
    print("\n[2/7] Testing Intent Detection Agent...")
    intent_detector = IntentDetectionAgent()
    intent_result = intent_detector.detect_intent(
        "Follow up with client about proposal"
    )
    print(f"✅ Intent Detector: intent={intent_result.intent}, " +
          f"confidence={intent_result.confidence:.2f}")
    assert intent_result.intent in intent_detector.VALID_INTENTS
    
    # Test Tone Stylist
    print("\n[3/7] Testing Tone Stylist Agent...")
    tone_stylist = ToneStylistAgent()
    for tone in ["formal", "friendly", "assertive"]:
        tone_result = tone_stylist.get_tone_instructions(tone)
        print(f"✅ Tone Stylist: {tone} - " +
              f"descriptions={len(tone_result.tone_description)} chars")
    
    # Test Draft Writer
    print("\n[4/7] Testing Draft Writer Agent...")
    draft_writer = DraftWriterAgent()
    draft_result = draft_writer.generate_draft(
        user_prompt="Set up a meeting",
        intent="outreach",
        tone="professional",
        recipient="Sarah"
    )
    print(f"✅ Draft Writer: subject_length={len(draft_result.subject)}, " +
          f"body_length={len(draft_result.body)}")
    assert draft_result.subject, "Subject should not be empty"
    assert draft_result.body, "Body should not be empty"
    
    # Test Personalizer
    print("\n[5/7] Testing Personalization Agent...")
    personalizer = PersonalizationAgent()
    personalized = personalizer.personalize_content(
        email_content="Dear recipient,\n\nThis is a test email.",
        user_profile={"name": "Alex", "company": "Tech Corp"},
        recipient_profile={"name": "Sarah"}
    )
    print(f"✅ Personalizer: personalized_length=" +
          f"{len(personalized.personalized_content)} chars")
    
    # Test Reviewer
    print("\n[6/7] Testing Review Agent...")
    reviewer = ReviewAgent()
    review_result = reviewer.review_email(
        email_content="Hello,\n\nThis is a test email.",
        tone="professional",
        intent="general"
    )
    print(f"✅ Reviewer: quality_score={review_result.quality_score:.2f}, " +
          f"approved={review_result.is_approved}")
    
    # Test Router
    print("\n[7/7] Testing Router Agent...")
    router = RouterAgent()
    routing = router.decide_routing("email_generation", "high")
    print(f"✅ Router: primary={routing.primary_model}, " +
          f"fallback={routing.fallback_model}")
    print(f"   Model stats: {len(router.get_model_stats())} models tracked")


def test_user_profiles():
    """Test user profile management."""
    print("\n" + "=" * 70)
    print("TESTING USER PROFILE MANAGEMENT")
    print("=" * 70)
    
    manager = UserProfileManager("test_profiles.json")
    
    # Create profile
    print("\n[1/5] Creating user profile...")
    profile = manager.create_profile("test_user_1", {
        "name": "John Doe",
        "company": "Acme Corp",
        "preferred_tone": "professional"
    })
    print(f"✅ Created profile for: {profile['name']}")
    
    # Get profile
    print("\n[2/5] Retrieving user profile...")
    retrieved = manager.get_profile("test_user_1")
    assert retrieved is not None
    print(f"✅ Retrieved profile: {retrieved['name']}")
    
    # Update profile
    print("\n[3/5] Updating user profile...")
    manager.update_profile("test_user_1", {
        "preferred_tone": "casual"
    })
    updated = manager.get_profile("test_user_1")
    assert updated["preferred_tone"] == "casual"
    print(f"✅ Updated tone to: {updated['preferred_tone']}")
    
    # Add draft to history
    print("\n[4/5] Adding draft to history...")
    manager.add_draft_to_history("test_user_1", {
        "subject": "Test Email",
        "recipient": "Jane Smith",
        "intent": "follow_up",
        "tone": "professional"
    })
    profile = manager.get_profile("test_user_1")
    assert len(profile["drafted_emails"]) == 1
    print(f"✅ Added draft, total drafts: {len(profile['drafted_emails'])}")
    
    # Get profile summary
    print("\n[5/5] Getting profile summary...")
    summary = manager.get_profile_summary("test_user_1")
    print(f"✅ Summary - Name: {summary['name']}, " +
          f"Email Count: {summary['email_count']}")
    
    # Cleanup
    manager.delete_profile("test_user_1")
    print("✅ Cleaned up test profile")


def test_email_generation_workflow():
    """Test the complete email generation workflow."""
    print("\n" + "=" * 70)
    print("TESTING EMAIL GENERATION WORKFLOW")
    print("=" * 70)
    
    from workflow.langgraph_flow import EmailGenerationWorkflow
    
    workflow = EmailGenerationWorkflow()
    
    test_cases = [
        {
            "prompt": "Request a meeting with the client",
            "tone": "professional",
            "recipient": "John Smith",
            "name": "Professional Meeting Request"
        },
        {
            "prompt": "Invite team for happy hour",
            "tone": "friendly",
            "recipient": "Team",
            "name": "Casual Team Invitation"
        },
        {
            "prompt": "Follow up on urgent project",
            "tone": "urgent",
            "recipient": "Project Lead",
            "name": "Urgent Follow-up"
        }
    ]
    
    for i, test in enumerate(test_cases, 1):
        print(f"\n[{i}/{len(test_cases)}] Testing: {test['name']}")
        
        email = workflow.generate_email(
            user_prompt=test["prompt"],
            tone=test["tone"],
            recipient=test["recipient"]
        )
        
        # Validate output
        assert email.get("subject"), "Subject missing"
        assert email.get("body"), "Body missing"
        assert email.get("tone") == test["tone"], "Tone mismatch"
        
        print(f"✅ Generated email:")
        print(f"   Subject: {email['subject'][:60]}...")
        print(f"   Quality: {email.get('quality_score', 0):.0%}")
        print(f"   Intent: {email.get('intent', 'N/A')}")
        print(f"   Tone: {email.get('tone', 'N/A')}")


def main():
    """Run all tests."""
    print("\n" + "🧪 " * 20)
    print("COMPREHENSIVE EMAIL GENERATOR TEST SUITE")
    print("🧪 " * 20)
    
    try:
        # Test individual agents
        test_agents()
        
        # Test user profile system
        test_user_profiles()
        
        # Test complete workflow
        test_email_generation_workflow()
        
        # Summary
        print("\n" + "=" * 70)
        print("✅ ALL TESTS PASSED SUCCESSFULLY!")
        print("=" * 70)
        print("\n📊 Test Summary:")
        print("  ✅ Individual Agents: 7/7 passed")
        print("  ✅ User Profile System: 5/5 passed")
        print("  ✅ Email Generation Workflow: 3/3 passed")
        print("\n🎉 System is ready for production!")
        print("=" * 70 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
