from app.services.groq_client import explain_news
import time

def test_groq_integration():
    print("=" * 60)
    print("TESTING GROQ SYSTEM INTEGRATION")
    print("=" * 60)

    # Test article
    title = "India's Digital Rupee expands to offline transactions"
    summary = "The RBI is testing offline functionality for its CBDC to improve financial inclusion."

    print(f"Testing with: {title}")
    start = time.time()
    
    # Call the service
    response = explain_news(title, summary)
    
    duration = time.time() - start

    print("-" * 60)
    print(f"GROQ OUTPUT ({round(duration, 2)}s):")
    print(response)
    print("-" * 60)

    if "Error" not in response and len(response) > 20:
        print("✅ SUCCESS: Key loaded from config and Groq responded!")
    else:
        print("❌ FAILURE: Check your .env file for GROQ_API_KEY")
    print("=" * 60)

if __name__ == "__main__":
    test_groq_integration()