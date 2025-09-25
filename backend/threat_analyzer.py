import json
from datetime import datetime
import numpy as np

class ThreatAnalyzer:
    def __init__(self, ml_model):
        self.ml_model = ml_model
        self.threat_history = []
        self.threat_count = 0
        
    def analyze_packet(self, packet_features, flow_features):
        """Analyze packet and flow features for threats"""
        analysis_result = {
            'timestamp': datetime.now().isoformat(),
            'packet_features': packet_features,
            'flow_features': flow_features,
            'threat_detected': False,
            'threat_level': 'low',
            'confidence': 0.0,
            'description': 'Normal traffic',
            'model_type': 'Unknown'
        }
        
        try:
            # Use ML model to detect anomalies
            ml_result = self.ml_model.detect_anomaly(flow_features)
            analysis_result['model_type'] = ml_result.get('model_type', 'Unknown')
            
            if ml_result.get('is_anomaly', False) and ml_result.get('anomaly_score', 0) > 0.6:
                analysis_result.update({
                    'threat_detected': True,
                    'confidence': ml_result['anomaly_score'],
                    'description': self._classify_threat(flow_features, ml_result['anomaly_score'])
                })
                
                # Determine threat level
                analysis_result['threat_level'] = self._determine_threat_level(
                    flow_features, 
                    ml_result['anomaly_score']
                )
                
                # Log the threat
                self.threat_count += 1
                analysis_result['threat_id'] = f"THREAT_{self.threat_count:06d}"
                self.threat_history.append(analysis_result)
                
                # Keep only last 1000 threats in memory
                if len(self.threat_history) > 1000:
                    self.threat_history = self.threat_history[-1000:]
            
            return analysis_result
            
        except Exception as e:
            analysis_result['error'] = str(e)
            analysis_result['description'] = f'Analysis error: {e}'
            return analysis_result
    
    def _classify_threat(self, features, anomaly_score):
        """Classify the type of threat based on features"""
        high_packets = features.get('packets_per_second', 0) > 1000
        high_ports = features.get('unique_ports', 0) > 20
        short_duration = features.get('flow_duration', 0) < 2
        large_bytes = features.get('bytes_per_second', 0) > 500000
        
        if high_packets and short_duration:
            return "Potential DDoS attack detected"
        elif high_ports and short_duration:
            return "Potential port scanning activity"
        elif large_bytes and short_duration:
            return "Potential data exfiltration"
        elif anomaly_score > 0.9:
            return "High-confidence network anomaly"
        elif anomaly_score > 0.7:
            return "Suspicious network activity"
        else:
            return "Network anomaly detected"
    
    def _determine_threat_level(self, features, anomaly_score):
        """Determine threat level"""
        if anomaly_score > 0.9:
            return 'critical'
        elif anomaly_score > 0.8:
            return 'high'
        elif anomaly_score > 0.7:
            return 'medium'
        else:
            return 'low'
    
    def get_recent_threats(self, count=10):
        """Get recent threats for dashboard display"""
        return self.threat_history[-count:] if self.threat_history else []
    
    def get_threat_stats(self):
        """Get threat statistics for dashboard"""
        recent_threats = self.threat_history[-100:]  # Last 100 threats
        threat_levels = [threat['threat_level'] for threat in recent_threats]
        
        return {
            'total_threats': self.threat_count,
            'recent_threats': len(recent_threats),
            'critical_count': sum(1 for level in threat_levels if level == 'critical'),
            'high_count': sum(1 for level in threat_levels if level == 'high'),
            'medium_count': sum(1 for level in threat_levels if level == 'medium'),
            'low_count': sum(1 for level in threat_levels if level == 'low')
        }