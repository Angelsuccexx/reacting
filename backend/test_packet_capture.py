import sys
import os
import time
sys.path.append(os.path.dirname(__file__))

from packet_capture import packet_capture
from ml_models import threat_detector

def test_packet_capture():
    print("📦 Testing Packet Capture System...")
    
    # Test 1: Start packet capture
    print("1. Starting packet capture...")
    start_result = packet_capture.start_capture()
    print(f"Start result: {start_result}")
    
    # Test 2: Capture packets for 5 seconds
    print("2. Capturing packets for 5 seconds...")
    time.sleep(5)
    
    # Test 3: Get capture statistics
    print("3. Getting capture statistics...")
    stats = packet_capture.get_capture_stats()
    print(f"Packets captured: {stats['total_packets']}")
    print(f"Protocols: {stats['protocol_distribution']}")
    print(f"Packets/sec: {stats['packets_per_second']:.2f}")
    
    # Test 4: Get features for ML analysis
    print("4. Getting recent features for ML...")
    features = packet_capture.get_recent_features(5)
    print(f"Feature samples: {features['feature_count']}")
    print(f"Feature dimension: {features['feature_dimension']}")
    
    if features['feature_count'] > 0:
        # Test 5: Test ML analysis on captured features
        print("5. Testing ML analysis on captured packets...")
        for i, feature_set in enumerate(features['features'][-3:]):
            ml_result = threat_detector.detect_anomalies(feature_set)
            print(f"Packet {i+1} ML result: {ml_result}")
    
    # Test 6: Stop capture
    print("6. Stopping packet capture...")
    stop_result = packet_capture.stop_capture()
    print(f"Stop result: {stop_result}")
    
    print("🎉 Packet capture testing completed!")

if __name__ == "__main__":
    test_packet_capture()