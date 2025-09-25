import sys
import os
sys.path.append(os.path.dirname(__file__))

from ml_models import threat_detector
import numpy as np

def test_ml_models():
    print("🧪 Testing ML Models...")
    
    # Test 1: Check if models are trained
    print("1. Checking model training status...")
    if threat_detector.is_trained:
        print("✅ Models are trained successfully")
    else:
        print("❌ Models failed to train")
        return False
    
    # Test 2: Test with normal traffic (10 features)
    print("\n2. Testing with normal traffic features...")
    normal_features = [0.04, 1, 1, 0.0, 0.001, 0.08, 1, 0, 0, 0]  # Normal HTTP
    result = threat_detector.detect_anomalies(normal_features)
    print(f"Normal traffic result: {result}")
    
    # Test 3: Test with malicious traffic (10 features)
    print("\n3. Testing with malicious traffic features...")
    malicious_features = [1.0, 1, 1, 0.0, 0.0001, 0.0001, 1, 1, 0, 0]  # Port scan
    result = threat_detector.detect_anomalies(malicious_features)
    print(f"Malicious traffic result: {result}")
    
    # Test 4: Test wrong dimension
    print("\n4. Testing feature dimension validation...")
    wrong_features = [1, 2, 3]  # Wrong dimension
    result = threat_detector.detect_anomalies(wrong_features)
    print(f"Wrong dimension test: {result}")
    
    print("\n🎉 ML Models testing completed!")
    return True

if __name__ == "__main__":
    test_ml_models()