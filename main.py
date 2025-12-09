"""Main entry point for the Email Generator application."""
import os
import sys

from dotenv import load_dotenv

# Load environment variables from .env file FIRST
load_dotenv()

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from workflow.langgraph_flow import EmailGenerationWorkflow
from memory.user_profiles import UserProfileManager


def test_email_generation():
    """Test the email generation pipeline."""
    print("🚀 Testing Email Generator Pipeline...\n")
    
    try:
        # Initialize workflow
        workflow = EmailGenerationWorkflow()
        profile_manager = UserProfileManager("src/memory/user_profiles.json")
        
        # Create test user profile
        profile_manager.create_profile("test_user", {
            "name": "Alex Johnson",
            "company": "Tech Corp",
            "preferred_tone": "professional"
        })
        
        # Test Case 1: Professional Follow-up
        print("=" * 60)
        print("TEST 1: Professional Follow-up Email")
        print("=" * 60)
        
        email1 = workflow.generate_email(
            user_prompt="Follow up with John about project deadline",
            tone="professional",
            recipient="John Smith"
        )
        
        print(f"Subject: {email1.get('subject', 'N/A')}")
        print(f"Intent: {email1.get('intent', 'N/A')}")
        print(f"Tone: {email1.get('tone', 'N/A')}")
        print(f"Quality Score: {email1.get('quality_score', 'N/A')}")
        print(f"\nBody Preview:")
        print(f"{email1.get('greeting', '')}")
        print(f"{email1.get('body', '')[:200]}...")
        print(f"{email1.get('closing', '')}")
        
        # Save to profile
        profile_manager.add_draft_to_history("test_user", {
            "subject": email1.get("subject", ""),
            "recipient": "John Smith",
            "intent": email1.get("intent", ""),
            "tone": email1.get("tone", "")
        })
        
        # Test Case 2: Casual Invitation
        print("\n" + "=" * 60)
        print("TEST 2: Casual Invitation Email")
        print("=" * 60)
        
        email2 = workflow.generate_email(
            user_prompt="Invite team members to team lunch next Friday",
            tone="friendly",
            recipient="Team"
        )
        
        print(f"Subject: {email2.get('subject', 'N/A')}")
        print(f"Intent: {email2.get('intent', 'N/A')}")
        print(f"Tone: {email2.get('tone', 'N/A')}")
        print(f"Quality Score: {email2.get('quality_score', 'N/A')}")
        print(f"\nBody Preview:")
        print(f"{email2.get('greeting', '')}")
        print(f"{email2.get('body', '')[:200]}...")
        
        # Test Case 3: Urgent Request
        print("\n" + "=" * 60)
        print("TEST 3: Urgent Request Email")
        print("=" * 60)
        
        email3 = workflow.generate_email(
            user_prompt="Need urgent assistance with client report by EOD",
            tone="urgent",
            recipient="Support Team"
        )
        
        print(f"Subject: {email3.get('subject', 'N/A')}")
        print(f"Intent: {email3.get('intent', 'N/A')}")
        print(f"Tone: {email3.get('tone', 'N/A')}")
        print(f"Quality Score: {email3.get('quality_score', 'N/A')}")
        
        # Display profile stats
        print("\n" + "=" * 60)
        print("PROFILE STATISTICS")
        print("=" * 60)
        profile = profile_manager.get_profile("test_user")
        if profile:
            print(f"User: {profile.get('name', 'N/A')}")
            print(f"Company: {profile.get('company', 'N/A')}")
            print(f"Drafts Generated: {len(profile.get('drafted_emails', []))}")
            print(f"Profile Created: {profile.get('created_at', 'N/A')}")
        
        print("\n✅ All tests completed successfully!\n")
        
    except Exception as e:
        print(f"❌ Error during testing: {str(e)}")
        import traceback
        traceback.print_exc()


def run_interactive_mode():
    """Run the application in interactive mode."""
    print("📧 Email Generator - Interactive Mode")
    print("=" * 50)
    
    workflow = EmailGenerationWorkflow()
    
    while True:
        print("\nOptions:")
        print("1. Generate Email")
        print("2. Test All Features")
        print("3. Exit")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == "1":
            user_prompt = input("What's the email about? ").strip()
            if not user_prompt:
                print("❌ Please enter a prompt")
                continue
            
            tone = input(
                "Email tone (professional/formal/friendly/casual/urgent): "
            ).strip() or "professional"
            recipient = input("Recipient name (optional): ").strip() or None
            
            print("\n✨ Generating email...")
            try:
                email = workflow.generate_email(
                    user_prompt=user_prompt,
                    tone=tone,
                    recipient=recipient
                )
                
                print("\n📧 Generated Email:")
                print("-" * 50)
                print(f"Subject: {email.get('subject', 'N/A')}")
                print(f"Quality: {email.get('quality_score', 0):.0%}")
                print("-" * 50)
                print(f"\n{email.get('greeting', '')}\n")
                print(f"{email.get('body', '')}\n")
                print(f"{email.get('closing', '')}")
                
            except Exception as e:
                print(f"❌ Error: {str(e)}")
        
        elif choice == "2":
            test_email_generation()
        
        elif choice == "3":
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid option")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Email Generator Application"
    )
    parser.add_argument(
        "--test",
        action="store_true",
        help="Run automated tests"
    )
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Run in interactive mode"
    )
    
    args = parser.parse_args()
    
    if args.test:
        test_email_generation()
    elif args.interactive:
        run_interactive_mode()
    else:
        # Default: show usage
        print("Email Generator Application")
        print("\nUsage:")
        print("  python main.py --test          # Run tests")
        print("  python main.py --interactive   # Interactive mode")
        print("  streamlit run src/ui/streamlit_app.py  # Web UI")
