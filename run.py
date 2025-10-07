#!/usr/bin/env python3
"""
Simple run script for the LLM-Powered Gmail Management System.
This script provides an easy way to run the application with proper setup checks.
"""

import os
import sys
import subprocess

def check_environment():
    """Check if required environment variables are set."""
    print("🔍 Checking environment setup...")
    
    # Check GEMINI_API_KEY
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ GEMINI_API_KEY environment variable is not set.")
        print("   Please run one of these setup scripts:")
        print("   - setup.bat (for Windows Command Prompt)")
        print("   - setup.ps1 (for Windows PowerShell)")
        print("   Or set manually:")
        print("   Command Prompt: set GEMINI_API_KEY=your-api-key")
        print("   PowerShell: $env:GEMINI_API_KEY=\"your-api-key\"")
        print("   Linux/Mac: export GEMINI_API_KEY=\"your-api-key\"")
        return False
    
    print(f"✅ GEMINI_API_KEY: {api_key[:10]}...{api_key[-4:]}")
    
    # Check if credentials.json exists
    if not os.path.exists("credentials.json"):
        print("❌ credentials.json file not found.")
        print("   Please download it from Google Developers Console:")
        print("   https://developers.google.com/gmail/api/quickstart/python")
        print("   And place it in this folder.")
        return False
    
    print("✅ credentials.json found")
    
    return True

def main():
    """Main function to run the Gmail management system."""
    print("🚀 LLM-Powered Gmail Management System")
    print("=" * 50)
    
    # Check environment
    if not check_environment():
        print("\n❌ Setup incomplete. Please fix the issues above and try again.")
        print("   See setup_guide.md for detailed instructions.")
        sys.exit(1)
    
    print("\n✅ Environment setup complete!")
    
    # Ask user what they want to do
    print("\n📋 Available Options:")
    print("1. Test LLM integration only (no Gmail access)")
    print("2. Run full Gmail management system")
    print("3. Download attachments only (original functionality)")
    
    try:
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            print("\n🧪 Running LLM integration test...")
            subprocess.run([sys.executable, "test_llm_integration.py"])
            
        elif choice == "2":
            print("\n📧 Running full Gmail management system...")
            print("   This will access your Gmail account and analyze emails.")
            print("   You'll need to confirm any suggested actions.")
            subprocess.run([sys.executable, "attachment.py"])
            
        elif choice == "3":
            print("\n📎 Running attachment download only...")
            print("   This uses the original functionality to download attachments.")
            # We'll run attachment.py but it will handle the LLM integration gracefully
            subprocess.run([sys.executable, "attachment.py"])
            
        else:
            print("❌ Invalid choice. Please run the script again and select 1, 2, or 3.")
            
    except KeyboardInterrupt:
        print("\n\n👋 Operation cancelled by user.")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()
