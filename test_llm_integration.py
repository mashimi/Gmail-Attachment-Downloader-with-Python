#!/usr/bin/env python3
"""
Test script for LLM integration without Gmail access.
This script tests the LLM processor with sample email content to verify
that the Google Gemini Flash integration is working correctly.
"""

import os
import sys
from llm_processor import LLMEmailProcessor

def test_llm_integration():
    """Test the LLM integration with sample email content."""
    
    print("🔍 Testing LLM Integration with Google Gemini Flash")
    print("=" * 50)
    
    # Check if environment variables are set
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        print("❌ GEMINI_API_KEY environment variable not set.")
        print("Please set it using:")
        print("  export GEMINI_API_KEY=\"your-api-key\"")
        print("Or on Windows:")
        print("  set GEMINI_API_KEY=your-api-key")
        return False
    
    print(f"✅ Gemini API Key: {api_key[:10]}...{api_key[-4:]}")
    
    try:
        # Initialize LLM processor
        print("\n🔄 Initializing LLM processor...")
        processor = LLMEmailProcessor(api_key=api_key)
        
        if not processor.model:
            print("❌ Failed to initialize LLM model")
            return False
        
        print("✅ LLM processor initialized successfully")
        
        # Test with sample emails
        test_emails = [
            {
                "subject": "Exclusive Offer: Save 50% on Your Next Purchase!",
                "body": "Hi there, don't miss out on our amazing Black Friday deals. Use code BF50 at checkout. Limited time offer!"
            },
            {
                "subject": "Meeting Reminder: Project Review",
                "body": "Hi team, this is a reminder about our project review meeting scheduled for tomorrow at 2 PM in Conference Room B."
            },
            {
                "subject": "Your monthly invoice from Cloud Services Inc.",
                "body": "Dear Customer, please find attached your invoice for services rendered in October. Total due: $123.45. Payment due by November 15th."
            },
            {
                "subject": "Dinner Plans Tonight?",
                "body": "Hey, are we still on for dinner at 7 PM? Let me know if you can make it. Looking forward to catching up!"
            }
        ]
        
        print("\n🧪 Testing LLM analysis with sample emails...")
        print("-" * 50)
        
        for i, email in enumerate(test_emails, 1):
            print(f"\n📧 Test Email {i}:")
            print(f"   Subject: {email['subject']}")
            
            try:
                analysis = processor.analyze_email(email['subject'], email['body'])
                
                print(f"   ✅ Analysis successful:")
                print(f"      Category: {analysis['category']}")
                print(f"      Summary: {analysis['summary']}")
                print(f"      Suggested Action: {analysis['suggested_action']}")
                
            except Exception as e:
                print(f"   ❌ Analysis failed: {e}")
                return False
        
        print("\n🎉 All tests completed successfully!")
        print("\n📝 Next steps:")
        print("   1. Run 'python attachment.py' to test with your actual Gmail account")
        print("   2. Use search queries like 'from:newsletter' or 'subject:report'")
        print("   3. The script will ask for confirmation before any actions")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        print("\n🔧 Troubleshooting tips:")
        print("   - Ensure Vertex AI API is enabled in your Google Cloud project")
        print("   - Run 'gcloud auth application-default login' to authenticate")
        print("   - Check your GCP_PROJECT_ID is correct")
        return False

if __name__ == "__main__":
    success = test_llm_integration()
    sys.exit(0 if success else 1)
