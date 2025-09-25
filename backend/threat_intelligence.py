# threat_intelligence.py
import requests
import json

class ThreatIntelligence:
    def __init__(self):
        self.known_malicious_ips = set()
        self.vulnerable_ports = {21, 23, 135, 139, 445}  # FTP, Telnet, etc.
    
    def check_ip_reputation(self, ip_address):
        # AbuseIPDB API check (free tier)
        try:
            response = requests.get(
                f"https://api.abuseipdb.com/api/v2/check",
                params={'ipAddress': ip_address, 'maxAgeInDays': 90},
                headers={'Key': 'YOUR_API_KEY', 'Accept': 'application/json'}
            )
            return response.json()
        except:
            return {"abuseConfidenceScore": 0}
    
    def is_suspicious_port(self, port):
        return port in self.vulnerable_ports