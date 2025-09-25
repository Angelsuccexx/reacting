# attack_detector.py
import time
from collections import defaultdict, deque

class AttackDetector:
    def __init__(self):
        self.port_scan_history = defaultdict(lambda: deque(maxlen=100))
        self.ddos_history = deque(maxlen=60)
        self.active_threats = []
        
    def analyze_packet(self, features):
        threats = []
        
        # Detect port scanning
        if self._detect_port_scan(features):
            threats.append({"type": "port_scan", "severity": "HIGH"})
        
        # Detect DDoS
        if self._detect_ddos(features):
            threats.append({"type": "ddos", "severity": "CRITICAL"})
            
        return threats[0] if threats else None
    
    def _detect_port_scan(self, features):
        src_ip = features.get('src_ip')
        dst_port = features.get('dst_port')
        
        if src_ip and dst_port:
            current_time = time.time()
            self.port_scan_history[src_ip].append((current_time, dst_port))
            
            # Check for rapid port scanning
            recent_scans = [scan for scan in self.port_scan_history[src_ip] 
                          if current_time - scan[0] < 60]
            
            if len(recent_scans) > 20:  # More than 20 ports in 60 seconds
                return True
        return False
    
    def _detect_ddos(self, features):
        current_time = time.time()
        self.ddos_history.append(current_time)
        
        # Check packet rate (last 10 seconds)
        recent_packets = [t for t in self.ddos_history if current_time - t < 10]
        return len(recent_packets) > 500  # More than 500 packets/seconds
    
    def get_active_threats(self):
        return self.active_threats