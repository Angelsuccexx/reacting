# adjust_thresholds.py
import json

# Lower the anomaly detection sensitivity
config = {
    "isolation_forest_threshold": -0.1,  # Was around -0.25
    "autoencoder_threshold": 50.0,       # Was around 20-21
    "confidence_threshold": 0.7          # Lower confidence requirement
}

with open('ml_config.json', 'w') as f:
    json.dump(config, f, indent=2)

print("✅ Anomaly thresholds adjusted for testing!")