import numpy as np
from datetime import datetime
import time

class FeatureExtractor:
    def __init__(self):
        self.flow_data = {}
        self.time_window = 300
        
    def extract_features_from_packet(self, packet):
        """Extract features from a single packet"""
        try:
            features = {}
            
            # For now, we'll simulate packet features since we're not doing real packet capture yet
            features = self._simulate_packet_features()
            features['timestamp'] = datetime.now().isoformat()
            return features
            
        except Exception as e:
            print(f"Error extracting features: {e}")
            return None
    
    def _simulate_packet_features(self):
        """Simulate packet features for testing"""
        # Simulate normal network traffic with occasional anomalies
        if np.random.random() > 0.95:  # 5% chance of anomaly
            return {
                'src_ip': '192.168.1.' + str(np.random.randint(100, 200)),
                'dst_ip': '10.0.0.' + str(np.random.randint(1, 50)),
                'protocol': 6,  # TCP
                'packet_size': np.random.randint(1000, 5000),  # Large packet
                'src_port': np.random.randint(1024, 65535),
                'dst_port': np.random.randint(1, 1024),
                'simulated': True
            }
        else:
            return {
                'src_ip': '192.168.1.' + str(np.random.randint(1, 100)),
                'dst_ip': '8.8.8.' + str(np.random.randint(1, 10)),
                'protocol': np.random.choice([6, 17]),  # TCP or UDP
                'packet_size': np.random.randint(40, 1500),
                'src_port': np.random.randint(1024, 65535),
                'dst_port': np.random.choice([80, 443, 53, 22]),  # Common ports
                'simulated': True
            }
    
    def update_flow_statistics(self, packet_features):
        """Update flow-based statistics"""
        if not packet_features:
            return self._create_sample_flow_features()
            
        flow_key = f"{packet_features.get('src_ip', 'unknown')}_{packet_features.get('dst_ip', 'unknown')}_{packet_features.get('protocol', 0)}"
        
        if flow_key not in self.flow_data:
            self.flow_data[flow_key] = {
                'packet_count': 0,
                'total_bytes': 0,
                'start_time': datetime.now(),
                'ports_contacted': set(),
                'last_activity': datetime.now()
            }
        
        flow = self.flow_data[flow_key]
        flow['packet_count'] += 1
        flow['total_bytes'] += packet_features.get('packet_size', 0)
        flow['last_activity'] = datetime.now()
        
        if 'dst_port' in packet_features:
            flow['ports_contacted'].add(packet_features['dst_port'])
        
        return self._create_flow_features(flow_key, flow)
    
    def _create_flow_features(self, flow_key, flow_data):
        """Create ML-ready features from flow data"""
        duration = (datetime.now() - flow_data['start_time']).total_seconds()
        
        features = {
            'flow_duration': duration,
            'packet_count': flow_data['packet_count'],
            'total_bytes': flow_data['total_bytes'],
            'bytes_per_second': flow_data['total_bytes'] / max(duration, 1),
            'packets_per_second': flow_data['packet_count'] / max(duration, 1),
            'unique_ports': len(flow_data['ports_contacted']),
            'avg_packet_size': flow_data['total_bytes'] / max(flow_data['packet_count'], 1),
            'is_active': 1 if duration < 60 else 0
        }
        
        return features
    
    def _create_sample_flow_features(self):
        """Create sample flow features for testing"""
        return {
            'flow_duration': np.random.uniform(1, 60),
            'packet_count': np.random.randint(10, 1000),
            'total_bytes': np.random.randint(1000, 50000),
            'bytes_per_second': np.random.uniform(100, 10000),
            'packets_per_second': np.random.uniform(1, 100),
            'unique_ports': np.random.randint(1, 10),
            'avg_packet_size': np.random.uniform(50, 1500),
            'is_active': np.random.choice([0, 1])
        }
    
    def cleanup_old_flows(self):
        """Remove old flows"""
        current_time = datetime.now()
        expired_flows = []
        
        for flow_key, flow_data in self.flow_data.items():
            if (current_time - flow_data['last_activity']).total_seconds() > self.time_window:
                expired_flows.append(flow_key)
        
        for flow_key in expired_flows:
            del self.flow_data[flow_key]
    
    @property
    def active_flows_count(self):
        return len(self.flow_data)