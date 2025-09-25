import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_basic_imports():
    """Test if basic imports work"""
    try:
        import flask
        import pandas
        import numpy
        import joblib
        print("✓ Basic imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_ml_model():
    """Test ML model initialization"""
    try:
        from ml_models import ThreatDetectionModel
        model = ThreatDetectionModel()
        print("✓ ML model initialized successfully")
        
        # Test detection
        test_features = {
            'flow_duration': 15.5,
            'packet_count': 200,
            'total_bytes': 15000,
            'bytes_per_second': 967.7,
            'packets_per_second': 12.9,
            'unique_ports': 3,
            'avg_packet_size': 75,
            'is_active': 1
        }
        
        result = model.detect_anomaly(test_features)
        print(f"✓ Test detection: {result}")
        return True
        
    except Exception as e:
        print(f"✗ ML model test failed: {e}")
        return False

def test_feature_extractor():
    """Test feature extractor"""
    try:
        from feature_extractor import FeatureExtractor
        fe = FeatureExtractor()
        features = fe.extract_features_from_packet(None)
        print("✓ Feature extractor working")
        print(f"  Sample features: {features}")
        return True
    except Exception as e:
        print(f"✗ Feature extractor test failed: {e}")
        return False

if __name__ == '__main__':
    print("Testing simplified cybersecurity system...")
    
    success1 = test_basic_imports()
    success2 = test_ml_model()
    success3 = test_feature_extractor()
    
    if success1 and success2 and success3:
        print("\n🎉 All tests passed! System is ready.")
        print("\nYou can now run: python app.py")
    else:
        print("\n❌ Some tests failed. Please check the errors above.")