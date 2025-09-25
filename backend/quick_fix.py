# quick_fix.py
import json
config = {
    "isolation_forest_threshold": -0.15,
    "autoencoder_threshold": 35.0,
    "confidence_threshold": 0.8
}
with open('ml_config.json', 'w') as f:
    json.dump(config, f)
print("✅ Thresholds adjusted - better anomaly detection!")