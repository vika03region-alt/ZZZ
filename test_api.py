
#!/usr/bin/env python3
"""Quick API test script"""

import requests
import json

BASE_URL = "http://0.0.0.0:8000"

def test_health():
    """Test health endpoint"""
    response = requests.get(f"{BASE_URL}/")
    print(f"✅ Health check: {response.json()}")

def test_create_guide():
    """Test guide creation"""
    data = {
        "topic": "Заработок на AI в 2024",
        "model": "openai"
    }
    
    print(f"\n🚀 Creating guide: {data['topic']}")
    response = requests.post(f"{BASE_URL}/api/guides/create", json=data)
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ Guide created: {result['guide_id']}")
        print(f"   Title: {result['title']}")
        print(f"   Price: {result['price']}₽")
        return result['guide_id']
    else:
        print(f"❌ Error: {response.text}")
        return None

def test_analytics():
    """Test analytics endpoint"""
    response = requests.get(f"{BASE_URL}/api/analytics")
    print(f"\n📊 Analytics: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

if __name__ == "__main__":
    print("=== GuideFarm API Test ===\n")
    
    test_health()
    guide_id = test_create_guide()
    test_analytics()
    
    print("\n✅ All tests completed!")
    print(f"\n📚 API Docs: {BASE_URL}/docs")
