import requests
import json
import time

BASE_URL = "http://localhost:5000/api"

def test_api_endpoints():
    print("🌐 Testing API Endpoints...")
    
    # Test 1: Health check
    print("1. Testing health endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Health check: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        return False
    
    # Test 2: Start monitoring
    print("2. Testing monitoring start...")
    try:
        response = requests.post(f"{BASE_URL}/start-capture")
        print(f"Start monitoring: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"❌ Start monitoring failed: {e}")
    
    # Test 3: Get real-time data
    print("3. Testing real-time data endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/live-data")
        data = response.json()
        print(f"Live data: {response.status_code}")
        print(f"  - Packets/sec: {data.get('packets_per_second', 0)}")
        print(f"  - Active threats: {data.get('current_threats', 0)}")
        print(f"  - System load: {data.get('system_load', 0)}%")
    except Exception as e:
        print(f"❌ Live data failed: {e}")
    
    # Test 4: Get dashboard data
    print("4. Testing dashboard endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/dashboard")
        data = response.json()
        print(f"Dashboard data: {response.status_code}")
        print(f"  - Critical threats: {data.get('criticalThreats', 0)}")
        print(f"  - Packets analyzed: {data.get('packetsAnalyzed', 0)}")
        print(f"  - ML model status: {data.get('mlModelStatus', 'Unknown')}")
    except Exception as e:
        print(f"❌ Dashboard data failed: {e}")
    
    # Test 5: Get alerts
    print("5. Testing alerts endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/alerts")
        data = response.json()
        print(f"Alerts: {response.status_code} - {len(data.get('alerts', []))} alerts")
        for alert in data.get('alerts', [])[:3]:  # Show first 3 alerts
            print(f"  - {alert.get('level', '').upper()}: {alert.get('message', '')}")
    except Exception as e:
        print(f"❌ Alerts failed: {e}")
    
    # Test 6: Stop monitoring
    print("6. Testing monitoring stop...")
    try:
        response = requests.post(f"{BASE_URL}/stop-capture")
        print(f"Stop monitoring: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"❌ Stop monitoring failed: {e}")
    
    print("🎉 API testing completed!")
    return True

if __name__ == "__main__":
    # Make sure backend is running first
    print("🔧 Make sure the backend is running on http://localhost:5000")
    input("Press Enter when backend is running...")
    test_api_endpoints()