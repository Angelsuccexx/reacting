# ml_models.py - Enhanced AI Cybersecurity ML Engine
import numpy as np
import pandas as pd
import joblib
from sklearn.ensemble import IsolationForest
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler
from sklearn.svm import OneClassSVM
from tensorflow import keras
from tensorflow.keras import layers
import warnings
warnings.filterwarnings('ignore')

class CyberSecurityML:
    def __init__(self):
        # Multiple ML models for ensemble detection
        self.isolation_forest = IsolationForest(
            contamination=0.1, 
            random_state=42,
            n_estimators=100
        )
        self.one_class_svm = OneClassSVM(nu=0.1, kernel="rbf", gamma=0.1)
        self.dbscan = DBSCAN(eps=0.5, min_samples=10)
        
        # Autoencoder for deep anomaly detection
        self.autoencoder = self._build_autoencoder()
        self.scaler = StandardScaler()
        
        # Training state
        self.is_trained = False
        self.training_data_size = 0
        self.feature_names = [
            'packet_length', 'payload_size', 'is_tcp', 'is_udp', 'is_icmp',
            'ttl', 'ip_length', 'source_port', 'dest_port', 'tcp_flags'
        ]
        
        # Thresholds (will be calibrated during training)
        self.anomaly_threshold = -0.15
        self.mse_threshold = 20.0
        
    def _build_autoencoder(self):
        """Build a deep autoencoder for anomaly detection"""
        input_dim = 10  # Number of features
        
        encoder = keras.Sequential([
            layers.Dense(8, activation="relu", input_shape=(input_dim,)),
            layers.Dense(6, activation="relu"),
            layers.Dense(4, activation="relu")
        ])
        
        decoder = keras.Sequential([
            layers.Dense(6, activation="relu", input_shape=(4,)),
            layers.Dense(8, activation="relu"),
            layers.Dense(input_dim, activation="linear")
        ])
        
        autoencoder = keras.Sequential([encoder, decoder])
        autoencoder.compile(optimizer='adam', loss='mse')
        
        return autoencoder
    
    def train_models(self, normal_traffic_data, epochs=50):
        """Train all ML models with normal traffic data"""
        if len(normal_traffic_data) < 20:
            print("⚠️  Insufficient training data. Need at least 20 samples.")
            return False
            
        try:
            # Convert to numpy array
            X = np.array(normal_traffic_data)
            self.training_data_size = X.shape[0]
            
            print(f"🔄 Training ML models with {self.training_data_size} samples...")
            
            # Standardize the data
            X_scaled = self.scaler.fit_transform(X)
            
            # 1. Train Isolation Forest
            print("📊 Training Isolation Forest...")
            self.isolation_forest.fit(X_scaled)
            
            # 2. Train One-Class SVM
            print("🔍 Training One-Class SVM...")
            self.one_class_svm.fit(X_scaled)
            
            # 3. Train Autoencoder
            print("🧠 Training Deep Autoencoder...")
            history = self.autoencoder.fit(
                X_scaled, X_scaled,
                epochs=epochs,
                batch_size=32,
                shuffle=True,
                verbose=0,
                validation_split=0.2
            )
            
            # 4. Calibrate thresholds based on training data
            self._calibrate_thresholds(X_scaled)
            
            self.is_trained = True
            print("✅ ML Models trained successfully!")
            print(f"   - Anomaly threshold: {self.anomaly_threshold:.3f}")
            print(f"   - MSE threshold: {self.mse_threshold:.2f}")
            
            return True
            
        except Exception as e:
            print(f"❌ Training failed: {e}")
            return False
    
    def _calibrate_thresholds(self, X_scaled):
        """Calibrate anomaly detection thresholds based on training data"""
        # Get scores from trained models
        if_scores = self.isolation_forest.decision_function(X_scaled)
        reconstructions = self.autoencoder.predict(X_scaled, verbose=0)
        mse_scores = np.mean(np.power(X_scaled - reconstructions, 2), axis=1)
        
        # Set thresholds at 95th percentile of normal data
        self.anomaly_threshold = np.percentile(if_scores, 5)  # 5% most anomalous in normal data
        self.mse_threshold = np.percentile(mse_scores, 95)   # 95th percentile of reconstruction error
    
    def detect_anomaly(self, features):
        """Advanced anomaly detection using ensemble methods"""
        if not self.is_trained:
            return self._default_response(features, "Models not trained")
        
        if len(features) != 10:
            return self._error_response(f"Expected 10 features, got {len(features)}")
        
        try:
            # Convert and scale features
            X = np.array(features).reshape(1, -1)
            X_scaled = self.scaler.transform(X)
            
            # 1. Isolation Forest Detection
            if_score = self.isolation_forest.decision_function(X_scaled)[0]
            if_anomaly = if_score < self.anomaly_threshold
            
            # 2. Autoencoder Reconstruction Error
            reconstruction = self.autoencoder.predict(X_scaled, verbose=0)
            mse = np.mean(np.power(X_scaled - reconstruction, 2))
            ae_anomaly = mse > self.mse_threshold
            
            # 3. One-Class SVM Detection
            svm_prediction = self.one_class_svm.predict(X_scaled)[0]
            svm_anomaly = svm_prediction == -1
            
            # Ensemble voting
            votes = [if_anomaly, ae_anomaly, svm_anomaly]
            anomaly_count = sum(votes)
            is_anomaly = anomaly_count >= 2  # Majority vote
            
            # Confidence calculation
            confidence = self._calculate_confidence(if_score, mse, anomaly_count)
            
            return {
                'is_anomaly': bool(is_anomaly),
                'confidence': float(confidence),
                'isolation_forest_score': float(if_score),
                'autoencoder_mse': float(mse),
                'ensemble_votes': {
                    'isolation_forest': bool(if_anomaly),
                    'autoencoder': bool(ae_anomaly),
                    'one_class_svm': bool(svm_anomaly)
                },
                'anomaly_threshold': float(self.anomaly_threshold),
                'mse_threshold': float(self.mse_threshold),
                'features_analyzed': len(features),
                'model_status': 'trained'
            }
            
        except Exception as e:
            return self._error_response(f"Analysis error: {str(e)}")
    
    def _calculate_confidence(self, if_score, mse, anomaly_count):
        """Calculate detection confidence score"""
        # Normalize isolation forest score (higher absolute value = more confident)
        if_confidence = min(1.0, abs(if_score) * 2)
        
        # Normalize MSE score (higher MSE = more confident if anomalous)
        mse_ratio = min(1.0, mse / self.mse_threshold)
        mse_confidence = min(1.0, mse_ratio)
        
        # Ensemble agreement bonus
        agreement_bonus = 0.0
        if anomaly_count == 3:  # All models agree
            agreement_bonus = 0.3
        elif anomaly_count == 2:  # Majority agree
            agreement_bonus = 0.1
        
        # Weighted combination
        confidence = (if_confidence * 0.4 + mse_confidence * 0.3 + agreement_bonus)
        return min(1.0, confidence)
    
    def _default_response(self, features, reason):
        """Return default response when models aren't trained"""
        return {
            'is_anomaly': False,
            'confidence': 0.5,
            'isolation_forest_score': 0.1,
            'autoencoder_mse': 15.0,
            'ensemble_votes': {
                'isolation_forest': False,
                'autoencoder': False,
                'one_class_svm': False
            },
            'anomaly_threshold': -0.15,
            'mse_threshold': 20.0,
            'features_analyzed': len(features),
            'model_status': reason,
            'recommendation': 'Train models with normal traffic data'
        }
    
    def _error_response(self, error_msg):
        """Return error response"""
        return {
            'is_anomaly': False,
            'confidence': 0.0,
            'error': error_msg,
            'features_analyzed': 0,
            'model_status': 'error'
        }
    
    def generate_synthetic_training_data(self, num_samples=1000):
        """Generate synthetic normal traffic data for initial training"""
        print("🔄 Generating synthetic training data...")
        
        # Typical normal traffic patterns
        normal_patterns = {
            'packet_length': (40, 1500),      # Common packet sizes
            'payload_size': (0, 1460),        # Typical payloads
            'is_tcp': (0.7, 0.3),            # 70% TCP, 30% UDP
            'is_udp': (0.3, 0.7),
            'is_icmp': (0.95, 0.05),         # 5% ICMP
            'ttl': (32, 255),                # Common TTL values
            'ip_length': (40, 1500),
            'source_port': (1024, 65535),    # Ephemeral ports
            'dest_port': (80, 443, 53, 22),  # Common services
            'tcp_flags': (16, 24, 18)        # Common flag combinations
        }
        
        synthetic_data = []
        for _ in range(num_samples):
            sample = []
            
            # Packet length (normal distribution around common sizes)
            sample.append(np.random.normal(600, 200))
            
            # Payload size
            sample.append(max(0, np.random.normal(500, 150)))
            
            # Protocol types (one-hot encoded)
            protocol = np.random.choice([0, 1, 2], p=[0.7, 0.25, 0.05])
            sample.extend([1 if protocol == i else 0 for i in range(3)])
            
            # TTL (typical values)
            sample.append(np.random.randint(50, 255))
            
            # IP length (correlated with packet length)
            sample.append(sample[0] + 20)  # Add IP header size
            
            # Ports
            sample.append(np.random.randint(1024, 65535))  # Source port
            sample.append(np.random.choice([80, 443, 53, 22, 3389, 21]))  # Dest port
            
            # TCP flags (common values)
            sample.append(np.random.choice([16, 24, 18, 2]))
            
            synthetic_data.append(sample)
        
        return synthetic_data
    
    def get_model_info(self):
        """Get information about the trained models"""
        return {
            'is_trained': self.is_trained,
            'training_data_size': self.training_data_size,
            'feature_names': self.feature_names,
            'anomaly_threshold': self.anomaly_threshold,
            'mse_threshold': self.mse_threshold,
            'models': ['Isolation Forest', 'Autoencoder', 'One-Class SVM']
        }

# Utility function for quick training
def train_with_synthetic_data():
    """Quick training with synthetic data for testing"""
    ml_engine = CyberSecurityML()
    synthetic_data = ml_engine.generate_synthetic_training_data(500)
    success = ml_engine.train_models(synthetic_data, epochs=30)
    return ml_engine if success else None

# Example usage
if __name__ == "__main__":
    print("🧪 Testing Enhanced ML Models...")
    
    # Create and train model
    ml = CyberSecurityML()
    training_data = ml.generate_synthetic_training_data(200)
    
    if ml.train_models(training_data):
        # Test with sample features
        test_features = [64, 44, 1, 0, 0, 64, 84, 54321, 80, 24]  # Normal HTTP traffic
        result = ml.detect_anomaly(test_features)
        print("✅ Test result:", result)
        
        # Test with potential anomaly
        anomaly_features = [1500, 1480, 1, 0, 0, 255, 1520, 12345, 4444, 2]  # Suspicious
        result2 = ml.detect_anomaly(anomaly_features)
        print("🚨 Anomaly test:", result2)