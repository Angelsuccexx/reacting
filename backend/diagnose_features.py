import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
import joblib
import json

def diagnose_feature_issue():
    print("🔍 Diagnosing Feature Dimension Issue...")
    
    # Check the trained scaler
    try:
        scaler = joblib.load('models/scaler.pkl')
        print(f"✅ Scaler expects {scaler.n_features_in_} features")
    except Exception as e:
        print(f"❌ Error loading scaler: {e}")
        return
    
    # Check feature names if available
    try:
        with open('models/feature_names.json', 'r') as f:
            feature_names = json.load(f)
        print(f"✅ Expected features: {feature_names}")
        print(f"✅ Number of expected features: {len(feature_names)}")
    except:
        print("ℹ️ No feature names file found")
    
    # Check what features are actually being extracted
    try:
        from feature_extractor import FeatureExtractor
        extractor = FeatureExtractor()
        print(f"✅ Feature extractor creates {extractor.feature_names} features")
        print(f"✅ Number of extracted features: {len(extractor.feature_names)}")
    except Exception as e:
        print(f"❌ Error checking feature extractor: {e}")
    
    # Test with sample data
    sample_features = np.random.rand(1, 9)  # 9 features like your current data
    print(f"\n🧪 Testing with current data shape: {sample_features.shape}")
    try:
        scaled = scaler.transform(sample_features)
        print("✅ Scaling successful with current features")
    except Exception as e:
        print(f"❌ Scaling failed: {e}")
    
    # Test with 10 features
    sample_features_10 = np.random.rand(1, 10)
    print(f"\n🧪 Testing with 10 features shape: {sample_features_10.shape}")
    try:
        scaled = scaler.transform(sample_features_10)
        print("✅ Scaling successful with 10 features")
    except Exception as e:
        print(f"❌ Scaling failed: {e}")

if __name__ == "__main__":
    diagnose_feature_issue()