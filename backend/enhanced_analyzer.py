# backend/enhanced_analyzer.py
import json
import pickle
from datetime import datetime
import numpy as np

class EnhancedThreatAnalyzer:
    def __init__(self, model_path=None):
        self.false_positives = set()
        self.whitelist_ips = set()
        self.confidence_threshold = 0.85
        self.feedback_data = []
        
        # Load existing model
        try:
            if model_path:
                with open(model_path, 'rb') as f:
                    self.model = pickle.load(f)
            else:
                # Fallback to your existing model loading logic
                self.model = self.load_default_model()
        except Exception as e:
            print(f"⚠️ Error loading model: {e}")
            self.model = None
    
    def load_default_model(self):
        # Add your existing model loading logic here
        # This should match what you already have in app.py
        try:
            # Example - adjust to match your current code
            with open('threat_model.pkl', 'rb') as f:
                return pickle.load(f)
        except:
            return None
    
    def analyze_with_confidence(self, features):
        if self.model is None:
            return {
                'is_threat': False,
                'confidence': 0.0,
                'type': 'unknown',
                'needs_review': True,
                'error': 'Model not loaded'
            }
        
        try:
            # Convert features to numpy array if needed
            if not isinstance(features, np.ndarray):
                features = np.array(features).reshape(1, -1)
            
            prediction_proba = self.model.predict_proba(features)[0]
            confidence = np.max(prediction_proba)
            predicted_class = self.model.predict(features)[0]
            
            # Check against whitelist (you'll need to pass IP context)
            source_ip = features.get('source_ip', '') if isinstance(features, dict) else ''
            if source_ip in self.whitelist_ips:
                return {
                    'is_threat': False,
                    'confidence': confidence,
                    'type': predicted_class,
                    'needs_review': False,
                    'whitelisted': True
                }
            
            return {
                'is_threat': predicted_class == 'malicious' and confidence > self.confidence_threshold,
                'confidence': float(confidence),
                'type': str(predicted_class),
                'needs_review': confidence < self.confidence_threshold and confidence > 0.5
            }
            
        except Exception as e:
            return {
                'is_threat': False,
                'confidence': 0.0,
                'type': 'error',
                'needs_review': True,
                'error': str(e)
            }
    
    def add_false_positive(self, ip, pattern_hash):
        """Add a false positive pattern to avoid future alerts"""
        self.false_positives.add((ip, pattern_hash))
        self.save_feedback_data()
    
    def whitelist_ip(self, ip):
        """Add IP to whitelist"""
        self.whitelist_ips.add(ip)
        self.save_feedback_data()
    
    def adjust_confidence_threshold(self, new_threshold):
        """Dynamically adjust sensitivity"""
        self.confidence_threshold = max(0.1, min(0.99, new_threshold))
    
    def save_feedback_data(self):
        """Save feedback for model retraining"""
        feedback = {
            'false_positives': list(self.false_positives),
            'whitelist_ips': list(self.whitelist_ips),
            'timestamp': datetime.now().isoformat()
        }
        try:
            with open('feedback_data.json', 'w') as f:
                json.dump(feedback, f, indent=2)
        except Exception as e:
            print(f"Error saving feedback: {e}")

# Singleton instance
enhanced_analyzer = EnhancedThreatAnalyzer()