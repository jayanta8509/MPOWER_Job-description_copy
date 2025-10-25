"""
Basic test script to check application startup and identify import issues
"""

import sys
import os

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test all imports to identify issues"""
    print("Testing imports...")
    
    try:
        from config import Config
        print("✓ Config import successful")
    except Exception as e:
        print(f"✗ Config import failed: {e}")
        return False
    
    try:
        # Test SerpAPI import
        from serpapi import GoogleSearch
        print("✓ SerpAPI import successful")
    except Exception as e:
        print(f"✗ SerpAPI import failed: {e}")
        print("  Trying alternative import...")
        try:
            import serpapi
            print(f"  Available in serpapi module: {dir(serpapi)}")
        except Exception as e2:
            print(f"  Alternative import also failed: {e2}")
    
    try:
        from openai import AsyncOpenAI
        print("✓ OpenAI import successful")
    except Exception as e:
        print(f"✗ OpenAI import failed: {e}")
    
    try:
        from quart import Quart
        print("✓ Quart import successful")
    except Exception as e:
        print(f"✗ Quart import failed: {e}")
    
    return True

def test_config():
    """Test configuration without requiring API keys"""
    print("\nTesting configuration...")
    
    # Temporarily set dummy values to avoid validation errors
    os.environ['OPENAI_API_KEY'] = 'test-key'
    os.environ['SERPAPI_KEY'] = 'test-key'
    
    try:
        from config import Config
        print(f"✓ Config loaded - Host: {Config.HOST}, Port: {Config.PORT}")
        return True
    except Exception as e:
        print(f"✗ Config test failed: {e}")
        return False

def test_services():
    """Test service imports"""
    print("\nTesting service imports...")
    
    try:
        # Try importing without initializing
        from services.job_description_service import JobDescriptionService
        print("✓ JobDescriptionService import successful")
    except Exception as e:
        print(f"✗ JobDescriptionService import failed: {e}")
    
    try:
        from services.skill_matching_service import SkillMatchingService  
        print("✓ SkillMatchingService import successful")
    except Exception as e:
        print(f"✗ SkillMatchingService import failed: {e}")
    
    try:
        from services.company_research_service import CompanyResearchService
        print("✓ CompanyResearchService import successful")
    except Exception as e:
        print(f"✗ CompanyResearchService import failed: {e}")

if __name__ == "__main__":
    print("🔍 Application Import Test\n")
    
    success = test_imports()
    if success:
        test_config()
        test_services()
    
    print("\n" + "="*50)
    print("Test completed. Check results above.")
    print("If SerpAPI import failed, we'll create a fallback solution.") 