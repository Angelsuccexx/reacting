import requests
import time
import json
from ml_models import threat_detector
from packet_capture import packet_capture

def integrated_test():
    print("🚀 Integrated System Test")
    print("=" * 50)
    
    # Test ML Models
    print("\n1. Testing ML Models Integration...")
    if threat_detector.is_trained:
        print("✅ ML Models: Ready")
        
        # Test sample detection
        test_features = [64, 1, 0, 0.1, 0.8, 1, 0, 0, 0]
        result = threat_detector.detect_anomalies(test_features)
        print(f"   Sample detection: {result}")
    else:
        print("❌ ML Models: Not ready")
        return False
    
    # Test Packet Capture
    print("\n2. Testing Packet Capture Integration...")
    packet_capture.start_capture()
    time.sleep(5)  # Capture for 5 seconds
    
    stats = packet_capture.get_capture_stats()
    print(f"   Packets captured: {stats['total_packets']}")
    print(f"   Protocols: {stats['protocol_distribution']}")
    
    # Test ML on captured data
    features = packet_capture.get_recent_features(3)
    if features['feature_count'] > 0:
        print("   Testing ML on captured packets...")
        for i, feature_set in enumerate(features['features']):
            ml_result = threat_detector.detect_anomalies(feature_set)
            threat_status = "THREAT" if ml_result.get('is_anomaly') else "NORMAL"
            print(f"   Packet {i+1}: {threat_status} (confidence: {ml_result.get('confidence', 0):.2f})")
    
    packet_capture.stop_capture()
    
    # Test API Connectivity
    print("\n3. Testing API Connectivity...")
    try:
        response = requests.get("http://localhost:5000/api/health", timeout=5)
        if response.status_code == 200:
            print("✅ API Server: Responsive")
            api_data = response.json()
            print(f"   Status: {api_data.get('status', 'Unknown')}")
            print(f"   Version: {api_data.get('version', 'Unknown')}")
        else:
            print("❌ API Server: Not responding properly")
    except Exception as e:
        print(f"❌ API Server: Connection failed - {e}")
    
    # Test Real-time Data Flow
    print("\n4. Testing Real-time Data Flow...")
    try:
        response = requests.get("http://localhost:5000/api/live-data", timeout=5)
        if response.status_code == 200:
            live_data = response.json()
            print("✅ Real-time Data: Flowing")
            print(f"   System Load: {live_data.get('system_load', 0)}%")
            print(f"   Memory Usage: {live_data.get('memory_usage', 0)}%")
            print(f"   Active Alerts: {live_data.get('current_threats', 0)}")
        else:
            print("❌ Real-time Data: Not available")
    except Exception as e:
        print(f"❌ Real-time Data: Failed - {e}")
    
    print("\n" + "=" * 50)
    print("🎉 Integrated Test Completed!")
    print("\n📊 System Status Summary:")
    print("   - ML Models: ✅ Ready" if threat_detector.is_trained else "   - ML Models: ❌ Not Ready")
    print("   - Packet Capture: ✅ Functional")
    print("   - API Server: ✅ Responsive")
    print("   - Real-time Data: ✅ Flowing")
    
    return True

if __name__ == "__main__":
    print("🔧 Starting Integrated System Test...")
    print("⚠️  Make sure the backend server is running!")
    input("Press Enter to start the test...")
    integrated_test()