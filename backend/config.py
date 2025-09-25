# config.py
import os

class Config:
    # API Keys (set these as environment variables in production)
    ABUSEIPDB_API_KEY = os.getenv('ABUSEIPDB_API_KEY', 'your_api_key_here')
    VIRUSTOTAL_API_KEY = os.getenv('VIRUSTOTAL_API_KEY', 'your_vt_key_here')
    
    # Security Thresholds
    SECURITY_THRESHOLDS = {
        'port_scan_ports_per_minute': 20,
        'ddos_packets_per_second': 500,
        'brute_force_attempts_per_minute': 15,
        'autoencoder_anomaly_threshold': 25.0,
        'isolation_forest_threshold': -0.15
    }
    
    # Alert Settings
    ALERT_SETTINGS = {
        'email_alerts': True,
        'sms_alerts': False,
        'log_retention_days': 30
    }