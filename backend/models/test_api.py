# test_api.py - Quick API tester
import requests

BASE_URL = "http://localhost:5000/api"

def test_endpoint(endpoint, method='GET', data=None):
    try:
        url = f"{BASE_URL}/{endpoint}"
        if method == 'GET':
            response = requests.get(url)
        else:
            response = requests.post(url, json=data)
        
        print(f"\n🔍 Testing {method} {endpoint}:")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ SUCCESS")
            print(f"   Response: {response.json()}")
        else:
            print("   ❌ FAILED")
            print(f"   Error: {response.text}")
    except Exception as e:
        print(f"   💥 CONNECTION ERROR: {e}")

# Run tests
if __name__ == "__main__":
    print("🧪 Testing ANGELSUCCESS API Endpoints...")
    
    # Test endpoints
    test_endpoint("health")
    test_endpoint("dashboard")
    test_endpoint("pricing")
    test_endpoint("start-capture", "POST", {})
    test_endpoint("admin/login", "POST", {"username": "admin", "password": "angelsuccess2024"})
    
    print("\n🎯 Testing completed!")