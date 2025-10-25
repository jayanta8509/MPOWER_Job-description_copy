#!/usr/bin/env python3
"""
Setup Guide for Job Description Generation API

This script helps users set up and test the application step by step.
"""

import os
import sys
import subprocess
from pathlib import Path

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def print_step(step_num, title, description):
    """Print a formatted step"""
    print(f"\n📋 Step {step_num}: {title}")
    print(f"   {description}")

def check_python_version():
    """Check if Python version is compatible"""
    print_header("Python Version Check")
    
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 8:
        print("✓ Python version is compatible")
        return True
    else:
        print("✗ Python 3.8+ required")
        return False

def check_dependencies():
    """Check if required dependencies are installed"""
    print_header("Dependency Check")
    
    required_packages = [
        'quart', 'openai', 'python-decouple', 'quart-cors'
    ]
    
    optional_packages = [
        'google-search-results'
    ]
    
    missing_required = []
    missing_optional = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package}")
            missing_required.append(package)
    
    for package in optional_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✓ {package} (optional)")
        except ImportError:
            print(f"⚠ {package} (optional - will use fallback)")
            missing_optional.append(package)
    
    return missing_required, missing_optional

def create_env_file():
    """Guide user through creating .env file"""
    print_header("Environment Configuration")
    
    env_file = Path('.env')
    
    if env_file.exists():
        print("✓ .env file already exists")
        response = input("Do you want to recreate it? (y/n): ").lower()
        if response != 'y':
            return
    
    print("\nCreating .env file...")
    print("You'll need the following API keys:")
    print("1. OpenAI API Key (required) - Get from: https://platform.openai.com/api-keys")
    print("2. SerpAPI Key (optional) - Get from: https://serpapi.com/dashboard")
    
    openai_key = input("\nEnter your OpenAI API Key (or press Enter to skip): ").strip()
    serpapi_key = input("Enter your SerpAPI Key (or press Enter to skip): ").strip()
    
    env_content = f"""# OpenAI API Configuration
OPENAI_API_KEY={openai_key}
OPENAI_MODEL=gpt-4o-mini
OPENAI_MAX_TOKENS=1500
OPENAI_TEMPERATURE=0.0

# SerpAPI Configuration (Optional)
SERPAPI_KEY={serpapi_key}

# Application Configuration
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_HOST=127.0.0.1
FLASK_PORT=5000

# CORS Configuration
CORS_ORIGINS=*
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✓ .env file created")
    
    if not openai_key:
        print("⚠ Warning: No OpenAI API key provided. You'll need to add it to the .env file.")
    
    if not serpapi_key:
        print("⚠ Info: No SerpAPI key provided. Company research will use fallback mode.")

def test_configuration():
    """Test the application configuration"""
    print_header("Configuration Test")
    
    try:
        from config import Config
        status = Config.get_status()
        
        print("Configuration Status:")
        for key, value in status.items():
            status_icon = "✓" if value else "✗"
            print(f"  {status_icon} {key}: {value}")
        
        # Try to validate
        Config.validate_config()
        print("\n✓ Configuration validation passed")
        return True
        
    except Exception as e:
        print(f"\n✗ Configuration error: {e}")
        return False

def test_basic_imports():
    """Test basic application imports"""
    print_header("Import Test")
    
    try:
        from services import CompanyResearchService, JobDescriptionService, SkillMatchingService
        print("✓ All services imported successfully")
        
        from app import create_app
        print("✓ App creation function imported successfully")
        
        return True
        
    except Exception as e:
        print(f"✗ Import error: {e}")
        return False

def run_test_server():
    """Test running the server"""
    print_header("Server Test")
    
    print("Testing server startup...")
    print("Note: This will start the server briefly to test functionality")
    
    try:
        # Set test environment variables
        os.environ['OPENAI_API_KEY'] = os.environ.get('OPENAI_API_KEY', 'test-key')
        os.environ['SERPAPI_KEY'] = os.environ.get('SERPAPI_KEY', 'test-key')
        
        from app import create_app
        app = create_app()
        
        print("✓ Server can be created successfully")
        print("\nTo start the server, run: python app.py")
        
        return True
        
    except Exception as e:
        print(f"✗ Server test failed: {e}")
        return False

def show_usage_examples():
    """Show API usage examples"""
    print_header("API Usage Examples")
    
    print("Once your server is running (python app.py), you can test these endpoints:")
    
    print("\n1. Health Check:")
    print("   GET http://127.0.0.1:5000/health")
    
    print("\n2. Generate Job Description (Basic):")
    print("   GET http://127.0.0.1:5000/generate-job-description?job_title=Software Developer")
    
    print("\n3. Generate Job Description (With Company):")
    print("   GET http://127.0.0.1:5000/generate-job-description?job_title=Data Scientist&company_name=Google&industry=technology")
    
    print("\n4. Research Company:")
    print("   GET http://127.0.0.1:5000/research-company?company_name=Microsoft&industry=technology")
    
    print("\nPostman Collection:")
    print("  - Import the URLs above into Postman")
    print("  - Set method to GET")
    print("  - Add query parameters as shown")

def main():
    """Main setup guide"""
    print("🚀 Job Description API Setup Guide")
    print("This guide will help you set up and test the application")
    
    # Step 1: Check Python version
    if not check_python_version():
        print("\nPlease upgrade to Python 3.8+ and try again")
        return
    
    # Step 2: Check dependencies
    missing_required, missing_optional = check_dependencies()
    
    if missing_required:
        print(f"\nMissing required packages: {', '.join(missing_required)}")
        print("Please install them with: pip install -r requirements.txt")
        return
    
    # Step 3: Create environment file
    create_env_file()
    
    # Step 4: Test configuration
    if not test_configuration():
        print("\nPlease fix configuration issues and try again")
        return
    
    # Step 5: Test imports
    if not test_basic_imports():
        print("\nPlease fix import issues and try again")
        return
    
    # Step 6: Test server
    if not run_test_server():
        print("\nPlease fix server issues and try again")
        return
    
    # Step 7: Show usage examples
    show_usage_examples()
    
    print_header("Setup Complete! 🎉")
    print("Your Job Description API is ready to use!")
    print("\nNext steps:")
    print("1. Run: python app.py")
    print("2. Test the endpoints shown above")
    print("3. Check the README.md for detailed documentation")

if __name__ == "__main__":
    main() 