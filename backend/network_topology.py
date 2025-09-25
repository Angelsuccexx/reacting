# network_topology.py - Complete version with missing method
import time
import subprocess
import re
from collections import defaultdict

class NetworkTopology:
    def __init__(self):
        self.discovered_devices = {}
        self.network_segments = []
    
    def discover_network_devices(self):
        """Discover devices on the local network"""
        devices = []
        
        try:
            # Simple ARP table scan for local devices
            result = subprocess.run(['arp', '-a'], capture_output=True, text=True)
            
            for line in result.stdout.split('\n'):
                if re.search(r'(\d+\.\d+\.\d+\.\d+)', line):
                    ip_match = re.search(r'(\d+\.\d+\.\d+\.\d+)', line)
                    mac_match = re.search(r'([0-9A-Fa-f]{2}[:-][0-9A-Fa-f]{2}[:-][0-9A-Fa-f]{2}[:-][0-9A-Fa-f]{2}[:-][0-9A-Fa-f]{2}[:-][0-9A-Fa-f]{2})', line)
                    
                    if ip_match and mac_match:
                        devices.append({
                            'ip': ip_match.group(1),
                            'mac': mac_match.group(1),
                            'status': 'active',
                            'last_seen': time.time()
                        })
        except Exception as e:
            print(f"Device discovery error: {e}")
            
        return devices

    def analyze_network_health(self):
        """Analyze overall network health and return metrics - ADDED MISSING METHOD"""
        try:
            # Get current devices
            current_devices = self.discover_network_devices()
            total_devices = len(current_devices)
            
            if total_devices == 0:
                return {
                    'health_score': 0,
                    'status': 'critical',
                    'active_devices': 0,
                    'total_devices': 0,
                    'uptime_percentage': 0,
                    'device_types': {},
                    'recommendations': ['No devices detected in network']
                }
            
            # Calculate health metrics
            active_devices = len([d for d in current_devices if d.get('status') == 'active'])
            uptime_percentage = (active_devices / total_devices) * 100
            
            # Determine health status based on active devices
            if uptime_percentage >= 90:
                status = 'healthy'
                health_score = 95
            elif uptime_percentage >= 70:
                status = 'degraded' 
                health_score = 75
            else:
                status = 'critical'
                health_score = 40
            
            # Analyze device types (simple classification by IP ranges)
            device_types = defaultdict(int)
            for device in current_devices:
                ip = device['ip']
                if ip.startswith('192.168.1.1') or ip.startswith('192.168.0.1'):
                    device_types['routers'] += 1
                elif ip.startswith('192.168.1.') or ip.startswith('192.168.0.'):
                    device_types['workstations'] += 1
                else:
                    device_types['other'] += 1
            
            # Generate recommendations
            recommendations = []
            if uptime_percentage < 90:
                recommendations.append(f"Network availability: {uptime_percentage:.1f}% - aim for >90%")
            if total_devices < 3:
                recommendations.append("Limited device visibility - expand monitoring range")
            if device_types.get('routers', 0) == 0:
                recommendations.append("No gateway/router detected - check network connectivity")
            
            # Add positive feedback for healthy networks
            if status == 'healthy':
                recommendations.append("Network operating at optimal health")
            
            return {
                'health_score': health_score,
                'status': status,
                'active_devices': active_devices,
                'total_devices': total_devices,
                'uptime_percentage': round(uptime_percentage, 1),
                'device_types': dict(device_types),
                'recommendations': recommendations,
                'last_updated': time.time()
            }
            
        except Exception as e:
            print(f"Network health analysis error: {e}")
            return {
                'health_score': 0,
                'status': 'error',
                'active_devices': 0,
                'total_devices': 0,
                'uptime_percentage': 0,
                'device_types': {},
                'recommendations': [f'Health analysis error: {str(e)}'],
                'last_updated': time.time()
            }

    def get_network_topology(self):
        """Get current network topology map"""
        try:
            devices = self.discover_network_devices()
            
            # Simple topology mapping (you can enhance this)
            topology = {
                'devices': devices,
                'connections': self._infer_connections(devices),
                'segments': self._identify_segments(devices),
                'timestamp': time.time()
            }
            
            return topology
            
        except Exception as e:
            print(f"Topology mapping error: {e}")
            return {'devices': [], 'connections': [], 'segments': [], 'timestamp': time.time()}

    def _infer_connections(self, devices):
        """Infer connections between devices based on IP proximity"""
        connections = []
        devices.sort(key=lambda x: [int(octet) for octet in x['ip'].split('.')])
        
        for i in range(len(devices) - 1):
            connections.append({
                'source': devices[i]['ip'],
                'target': devices[i + 1]['ip'],
                'type': 'lan'
            })
            
        return connections

    def _identify_segments(self, devices):
        """Identify network segments based on IP ranges"""
        segments = defaultdict(list)
        
        for device in devices:
            ip_parts = device['ip'].split('.')
            subnet = f"{ip_parts[0]}.{ip_parts[1]}.{ip_parts[2]}.0/24"
            segments[subnet].append(device)
            
        return [{'subnet': subnet, 'devices': devices} for subnet, devices in segments.items()]

    def get_device_health(self, ip_address):
        """Get health status for a specific device"""
        try:
            devices = self.discover_network_devices()
            target_device = next((d for d in devices if d['ip'] == ip_address), None)
            
            if not target_device:
                return {'status': 'not_found', 'health': 0}
            
            # Simple health check based on last seen time
            time_since_seen = time.time() - target_device.get('last_seen', 0)
            
            if time_since_seen < 300:  # 5 minutes
                health = 100
                status = 'healthy'
            elif time_since_seen < 1800:  # 30 minutes
                health = 60
                status = 'degraded'
            else:
                health = 10
                status = 'offline'
            
            return {
                'ip': ip_address,
                'status': status,
                'health_score': health,
                'last_seen': target_device.get('last_seen'),
                'time_since_seen': round(time_since_seen, 1)
            }
            
        except Exception as e:
            print(f"Device health check error for {ip_address}: {e}")
            return {'status': 'error', 'health': 0}