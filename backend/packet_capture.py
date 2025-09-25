# packet_capture.py - Corrected version
import time
import threading
from collections import deque
import numpy as np
from scapy.all import sniff, IP, TCP, UDP, ICMP
import scapy.all as scapy

class PacketCapture:
    def __init__(self):
        self.is_capturing = False
        self.capture_thread = None
        self.packets = deque(maxlen=1000)
        self.features_buffer = deque(maxlen=100)
        self.interface = None
        
    def start(self, interface=None):
        """Start packet capture"""
        if self.is_capturing:
            return {"status": "already_running"}
            
        self.interface = interface
        self.is_capturing = True
        self.capture_thread = threading.Thread(target=self._capture_packets, daemon=True)
        self.capture_thread.start()
        
        return {"status": "started", "interface": interface or "default"}
    
    def stop(self):
        """Stop packet capture"""
        self.is_capturing = False
        if self.capture_thread:
            self.capture_thread.join(timeout=2)
        return {"status": "stopped", "total_packets": len(self.packets)}
    
    def _capture_packets(self):
        """Background packet capture thread"""
        try:
            sniff(prn=self._process_packet, 
                  store=False, 
                  stop_filter=lambda x: not self.is_capturing,
                  iface=self.interface)
        except Exception as e:
            print(f"Packet capture error: {e}")
    
    def _process_packet(self, packet):
        """Process each captured packet"""
        if not self.is_capturing:
            return
            
        self.packets.append(packet)
        
        # Extract features for ML analysis
        features = self._extract_features(packet)
        if features:
            self.features_buffer.append(features)
    
    def _extract_features(self, packet):
        """Extract ML features from packet"""
        try:
            features = []
            
            # Basic packet features
            if packet.haslayer(IP):
                ip_layer = packet[IP]
                features.extend([
                    len(packet),                    # Packet length
                    len(ip_layer.payload) if ip_layer.payload else 0,  # Payload length
                    1 if packet.haslayer(TCP) else 0,  # Is TCP
                    1 if packet.haslayer(UDP) else 0,  # Is UDP
                    1 if packet.haslayer(ICMP) else 0, # Is ICMP
                    ip_layer.ttl,                  # TTL
                    ip_layer.len,                  # IP length
                ])
                
                # Protocol-specific features
                if packet.haslayer(TCP):
                    tcp_layer = packet[TCP]
                    features.extend([
                        tcp_layer.sport,           # Source port
                        tcp_layer.dport,           # Destination port
                        tcp_layer.flags,           # TCP flags
                    ])
                elif packet.haslayer(UDP):
                    udp_layer = packet[UDP]
                    features.extend([
                        udp_layer.sport,           # Source port
                        udp_layer.dport,           # Destination port
                        0,                         # Placeholder for TCP flags
                    ])
                else:
                    features.extend([0, 0, 0])     # Default values
                
                # Ensure we have exactly 10 features
                while len(features) < 10:
                    features.append(0)
                features = features[:10]
                
                return {
                    'timestamp': time.time(),
                    'features': features,
                    'src_ip': ip_layer.src if packet.haslayer(IP) else '0.0.0.0',
                    'dst_ip': ip_layer.dst if packet.haslayer(IP) else '0.0.0.0',
                    'protocol': 'TCP' if packet.haslayer(TCP) else 'UDP' if packet.haslayer(UDP) else 'ICMP' if packet.haslayer(ICMP) else 'OTHER'
                }
                
        except Exception as e:
            print(f"Feature extraction error: {e}")
            return None
        
        return None
    
    def get_recent_features(self, count=10):
        """Get recent features for ML analysis"""
        features = list(self.features_buffer)[-count:]
        return [f['features'] for f in features if 'features' in f]
    
    def get_capture_stats(self):
        """Get capture statistics"""
        protocols = {'tcp': 0, 'udp': 0, 'icmp': 0, 'other': 0}
        
        for packet in self.packets:
            if packet.haslayer(TCP):
                protocols['tcp'] += 1
            elif packet.haslayer(UDP):
                protocols['udp'] += 1
            elif packet.haslayer(ICMP):
                protocols['icmp'] += 1
            else:
                protocols['other'] += 1
        
        return {
            'total_packets': len(self.packets),
            'protocols': protocols,
            'is_capturing': self.is_capturing
        }

# For backward compatibility
def packet_capture():
    return PacketCapture()