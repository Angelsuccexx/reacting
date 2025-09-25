# app.py - ANGELSUCCESS AI Cybersecurity Dashboard Backend (FIXED ENDPOINTS)
import time
import json
import threading
import logging
import hashlib
import secrets
from datetime import datetime, timedelta
from collections import defaultdict, deque
from flask import Flask, jsonify, request
from flask_cors import CORS

# Configure logging
logging.basicConfig(level=logging.ERROR)
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

app = Flask(__name__)
CORS(app)

# ==================== DATA STORE ====================
class DataStore:
    def __init__(self):
        self.monitoring_status = False
        self.packets_captured = 0
        self.anomalies_detected = 0
        self.start_time = None
        self.alerts = deque(maxlen=50)
        self.recent_activity = deque(maxlen=100)
        self.user_tier = 'free'
        
        # Initialize with some activity
        self.recent_activity.append({
            'timestamp': datetime.now().isoformat(),
            'message': 'ANGELSUCCESS system initialized',
            'type': 'system',
            'ml_result': {'is_anomaly': False, 'confidence': 0.95}
        })

data_store = DataStore()

# ==================== PRICING DATA ====================
PRICING_DATA = {
    'free': {
        'name': 'Free',
        'price': 0,
        'features': [
            'Basic threat detection',
            'Real-time dashboard',
            '1 network interface',
            'Community support'
        ]
    },
    'pro': {
        'name': 'Professional', 
        'price': 49,
        'features': [
            'Advanced AI detection',
            '80% fewer false positives',
            '5 network interfaces',
            'Priority support',
            'Historical analytics'
        ]
    },
    'enterprise': {
        'name': 'Enterprise',
        'price': 199,
        'features': [
            'All Pro features',
            'Custom AI training',
            'Unlimited interfaces',
            '24/7 dedicated support',
            'SLA guarantee'
        ]
    }
}

# ==================== ADMIN AUTHENTICATION ====================
ADMIN_CREDENTIALS = {
    'username': 'admin',
    'password': 'angelsuccess2024'
}

admin_sessions = {}

# ==================== API ENDPOINTS ====================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '2.0.4',
        'company': 'ANGELSUCCESS',
        'system': {
            'monitoring_active': data_store.monitoring_status,
            'uptime_seconds': (datetime.now() - data_store.start_time).total_seconds() if data_store.start_time else 0,
            'packets_processed': data_store.packets_captured
        }
    })

@app.route('/api/dashboard', methods=['GET'])
def get_dashboard():
    """Main dashboard data endpoint"""
    try:
        # Calculate uptime
        uptime_seconds = 0
        if data_store.start_time and data_store.monitoring_status:
            uptime_seconds = (datetime.now() - data_store.start_time).total_seconds()
        
        # Calculate packets per second
        packets_per_second = 0
        if uptime_seconds > 0:
            packets_per_second = data_store.packets_captured / uptime_seconds
        
        # Security score calculation
        security_score = 85 if data_store.monitoring_status else 0
        if data_store.anomalies_detected > 0:
            security_score = max(60, security_score - (data_store.anomalies_detected * 2))
        
        level = "Excellent" if security_score >= 80 else "Good" if security_score >= 60 else "Fair"
        
        return jsonify({
            'monitoring_status': data_store.monitoring_status,
            'stats': {
                'packets_captured': data_store.packets_captured,
                'anomalies_detected': data_store.anomalies_detected,
                'uptime_seconds': uptime_seconds,
                'packets_per_second': round(packets_per_second, 2)
            },
            'security_score': {
                'score': security_score,
                'level': level,
                'threats_detected': data_store.anomalies_detected
            },
            'network_health': {
                'health_score': 95,
                'total_devices': 8,
                'unknown_devices': 0,
                'devices': [
                    {'ip': '192.168.1.1', 'status': 'router', 'last_seen': datetime.now().isoformat()},
                    {'ip': '192.168.1.100', 'status': 'workstation', 'last_seen': datetime.now().isoformat()}
                ]
            },
            'recent_activity': list(data_store.recent_activity)[-10:],
            'alerts': list(data_store.alerts)[-5:],
            'current_tier': data_store.user_tier,
            'model_status': {
                'is_trained': True,
                'accuracy': 0.98,
                'last_trained': datetime.now().isoformat()
            },
            'threat_map': [
                {'country': 'United States', 'threats': 12},
                {'country': 'China', 'threats': 8},
                {'country': 'Russia', 'threats': 5}
            ]
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/start-capture', methods=['POST'])
def start_capture():
    """Start packet capture monitoring"""
    try:
        if data_store.monitoring_status:
            return jsonify({'status': 'already_running', 'message': 'Monitoring is already active'})
        
        data_store.monitoring_status = True
        data_store.start_time = datetime.now()
        
        # Add system activity
        data_store.recent_activity.append({
            'timestamp': datetime.now().isoformat(),
            'message': 'Packet capture monitoring started',
            'type': 'system',
            'ml_result': {'is_anomaly': False, 'confidence': 0.95}
        })
        
        # Add startup alert
        data_store.alerts.append({
            'id': len(data_store.alerts) + 1,
            'timestamp': datetime.now().isoformat(),
            'message': 'ANGELSUCCESS monitoring activated',
            'severity': 'info',
            'type': 'system_start'
        })
        
        return jsonify({
            'status': 'started', 
            'message': 'Packet capture started successfully',
            'start_time': data_store.start_time.isoformat()
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/stop-capture', methods=['POST'])
def stop_capture():
    """Stop packet capture monitoring"""
    try:
        if not data_store.monitoring_status:
            return jsonify({'status': 'not_running', 'message': 'Monitoring is not active'})
        
        data_store.monitoring_status = False
        uptime_seconds = (datetime.now() - data_store.start_time).total_seconds() if data_store.start_time else 0
        
        # Add system activity
        data_store.recent_activity.append({
            'timestamp': datetime.now().isoformat(),
            'message': f'Packet capture stopped. Processed {data_store.packets_captured} packets in {uptime_seconds:.0f} seconds',
            'type': 'system',
            'ml_result': {'is_anomaly': False, 'confidence': 0.95}
        })
        
        return jsonify({
            'status': 'stopped', 
            'message': 'Packet capture stopped successfully',
            'total_packets': data_store.packets_captured,
            'anomalies_detected': data_store.anomalies_detected,
            'uptime_seconds': uptime_seconds
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/pricing', methods=['GET'])
def get_pricing():
    """Get pricing information"""
    return jsonify(PRICING_DATA)

@app.route('/api/contact-sales', methods=['POST'])
def contact_sales():
    """Handle sales contact requests"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'status': 'error', 'message': 'No data provided'}), 400
            
        email = data.get('email', 'No email provided')
        message = data.get('message', 'No message provided')
        
        print(f"📧 SALES INQUIRY RECEIVED:")
        print(f"   Email: {email}")
        print(f"   Message: {message}")
        print(f"   Time: {datetime.now().isoformat()}")
        
        return jsonify({
            'status': 'success', 
            'message': 'Thank you! Our sales team will contact you within 24 hours.',
            'reference_id': f"ANGEL-{int(time.time())}"
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/request-demo', methods=['POST'])
def request_demo():
    """Handle demo requests"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'status': 'error', 'message': 'No data provided'}), 400
            
        email = data.get('email', 'No email provided')
        company = data.get('company', 'Not specified')
        
        print(f"🎯 DEMO REQUEST RECEIVED:")
        print(f"   Email: {email}")
        print(f"   Company: {company}")
        print(f"   Time: {datetime.now().isoformat()}")
        
        return jsonify({
            'status': 'success', 
            'message': 'Demo scheduled! We will contact you to confirm the time.',
            'reference_id': f"DEMO-{int(time.time())}"
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/upgrade-tier', methods=['POST'])
def upgrade_tier():
    """Upgrade user tier"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'status': 'error', 'message': 'No data provided'}), 400
            
        tier = data.get('tier', 'free')
        
        if tier not in PRICING_DATA:
            return jsonify({'status': 'error', 'message': 'Invalid tier specified'})
        
        data_store.user_tier = tier
        
        # Add system activity
        data_store.recent_activity.append({
            'timestamp': datetime.now().isoformat(),
            'message': f'Upgraded to {PRICING_DATA[tier]["name"]} plan',
            'type': 'billing',
            'ml_result': {'is_anomaly': False, 'confidence': 0.95}
        })
        
        return jsonify({
            'status': 'success', 
            'message': f'Successfully upgraded to {PRICING_DATA[tier]["name"]} plan',
            'new_tier': tier,
            'price': PRICING_DATA[tier]['price']
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/admin/login', methods=['POST'])
def admin_login():
    """Admin authentication"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'success': False, 'error': 'No data provided'}), 400
            
        username = data.get('username', '')
        password = data.get('password', '')
        
        if (username == ADMIN_CREDENTIALS['username'] and 
            password == ADMIN_CREDENTIALS['password']):
            
            # Create session
            session_token = secrets.token_hex(32)
            admin_sessions[session_token] = {
                'username': username,
                'login_time': datetime.now(),
                'expires': datetime.now() + timedelta(hours=24)
            }
            
            # Auto-upgrade to enterprise for admin
            data_store.user_tier = 'enterprise'
            
            return jsonify({
                'success': True, 
                'session_token': session_token,
                'tier': 'enterprise',
                'message': 'Admin login successful'
            })
        else:
            return jsonify({
                'success': False, 
                'error': 'Invalid credentials'
            }), 401
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/admin/verify', methods=['POST'])
def verify_admin():
    """Verify admin session"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'valid': False, 'error': 'No data provided'})
            
        session_token = data.get('session_token', '')
        
        if session_token in admin_sessions:
            session = admin_sessions[session_token]
            if datetime.now() < session['expires']:
                return jsonify({
                    'valid': True,
                    'username': session['username'],
                    'tier': 'enterprise'
                })
            else:
                # Remove expired session
                del admin_sessions[session_token]
        
        return jsonify({'valid': False, 'error': 'Invalid or expired session'})
    except Exception as e:
        return jsonify({'valid': False, 'error': str(e)})

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get detailed statistics"""
    uptime_seconds = (datetime.now() - data_store.start_time).total_seconds() if data_store.start_time else 0
    
    return jsonify({
        'monitoring_status': data_store.monitoring_status,
        'packets_captured': data_store.packets_captured,
        'anomalies_detected': data_store.anomalies_detected,
        'uptime_seconds': uptime_seconds,
        'start_time': data_store.start_time.isoformat() if data_store.start_time else None,
        'current_tier': data_store.user_tier,
        'alerts_count': len(data_store.alerts),
        'activity_count': len(data_store.recent_activity)
    })

@app.route('/api/alerts', methods=['GET'])
def get_alerts():
    """Get all alerts"""
    return jsonify({
        'alerts': list(data_store.alerts),
        'total_count': len(data_store.alerts),
        'critical_count': len([a for a in data_store.alerts if a.get('severity') == 'critical'])
    })

# ==================== SIMULATION THREAD ====================
def simulate_packet_processing():
    """Background thread to simulate packet processing"""
    packet_id = 0
    while True:
        if data_store.monitoring_status:
            packet_id += 1
            data_store.packets_captured += 1
            
            # Simulate occasional anomalies (every 15-25 packets)
            if packet_id % 20 == 0:
                data_store.anomalies_detected += 1
                
                # Add anomaly alert
                data_store.alerts.append({
                    'id': len(data_store.alerts) + 1,
                    'timestamp': datetime.now().isoformat(),
                    'message': f'Potential security anomaly detected in packet #{packet_id}',
                    'severity': 'warning',
                    'type': 'anomaly_detected',
                    'source_ip': f'192.168.1.{packet_id % 255}',
                    'confidence': 0.87
                })
            
            # Add packet activity (log every 5th packet to avoid spam)
            if packet_id % 5 == 0:
                data_store.recent_activity.append({
                    'timestamp': datetime.now().isoformat(),
                    'message': f'Processed packet #{packet_id}',
                    'type': 'packet',
                    'ml_result': {
                        'is_anomaly': packet_id % 20 == 0,
                        'confidence': 0.95 if packet_id % 20 != 0 else 0.87,
                        'score': -0.1 if packet_id % 20 != 0 else -0.3
                    }
                })
        
        time.sleep(1)  # Process 1 packet per second when active

# Start simulation thread
simulation_thread = threading.Thread(target=simulate_packet_processing, daemon=True)
simulation_thread.start()

# ==================== ROOT ENDPOINT ====================
@app.route('/')
def index():
    return jsonify({
        'message': 'ANGELSUCCESS AI Cybersecurity Dashboard API',
        'version': '2.0.4',
        'company': 'ANGELSUCCESS Cybersecurity',
        'endpoints': {
            '/api/health': 'GET - System health check',
            '/api/dashboard': 'GET - Main dashboard data',
            '/api/start-capture': 'POST - Start monitoring',
            '/api/stop-capture': 'POST - Stop monitoring',
            '/api/pricing': 'GET - Pricing information',
            '/api/admin/login': 'POST - Admin authentication'
        },
        'status': 'operational'
    })

# ==================== ERROR HANDLING ====================
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'error': 'Endpoint not found', 
        'status': 404,
        'available_endpoints': [
            '/api/health',
            '/api/dashboard', 
            '/api/start-capture',
            '/api/stop-capture',
            '/api/pricing',
            '/api/admin/login'
        ]
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error', 'status': 500}), 500

@app.errorhandler(400)
def bad_request(error):
    return jsonify({'error': 'Bad request', 'status': 400}), 400

# ==================== MAIN EXECUTION ====================
if __name__ == '__main__':
    print("🚀 ANGELSUCCESS AI Cybersecurity Dashboard v2.0.4")
    print("📍 API Server: http://localhost:5000")
    print("🔐 Admin Login: username='admin', password='angelsuccess2024'")
    print("💼 Pricing Tiers: Free ($0) | Professional ($49) | Enterprise ($199)")
    print("=" * 60)
    print("✅ Available Endpoints:")
    print("   GET  /api/health           - System health check")
    print("   GET  /api/dashboard        - Complete dashboard data")
    print("   GET  /api/pricing          - Pricing information")
    print("   GET  /api/stats            - Detailed statistics")
    print("   GET  /api/alerts           - Security alerts")
    print("   POST /api/start-capture    - Start monitoring")
    print("   POST /api/stop-capture     - Stop monitoring")
    print("   POST /api/upgrade-tier     - Change plan")
    print("   POST /api/contact-sales    - Contact sales team")
    print("   POST /api/request-demo     - Request a demo")
    print("   POST /api/admin/login      - Admin authentication")
    print("=" * 60)
    
    try:
        app.run(host='0.0.0.0', port=5000, debug=False)
    except Exception as e:
        print(f"❌ Failed to start server: {e}")

        # Add these new endpoints to your existing app.py

@app.route('/api/threat-detection', methods=['GET'])
def get_threat_detection():
    """Get threat detection analytics"""
    return jsonify({
        'threats_today': data_store.anomalies_detected,
        'threats_week': data_store.anomalies_detected * 7,
        'threat_types': {
            'port_scan': 12,
            'ddos': 3,
            'malware': 8,
            'brute_force': 5,
            'suspicious_activity': 15
        },
        'trend': 'decreasing',  # increasing, decreasing, stable
        'risk_level': 'medium'  # low, medium, high, critical
    })

@app.route('/api/geo-threats', methods=['GET'])
def get_geo_threats():
    """Get geographical threat data"""
    return jsonify({
        'threats_by_country': [
            {'country': 'United States', 'threats': 45, 'code': 'US'},
            {'country': 'China', 'threats': 32, 'code': 'CN'},
            {'country': 'Russia', 'threats': 28, 'code': 'RU'},
            {'country': 'Germany', 'threats': 15, 'code': 'DE'},
            {'country': 'Brazil', 'threats': 12, 'code': 'BR'},
            {'country': 'India', 'threats': 18, 'code': 'IN'},
            {'country': 'Japan', 'threats': 9, 'code': 'JP'}
        ],
        'total_threats': 159,
        'top_source': 'United States'
    })

@app.route('/api/historical-data', methods=['GET'])
def get_historical_data():
    """Get historical AI intelligence data"""
    return jsonify({
        'daily_trends': [
            {'date': '2024-01-10', 'threats': 12, 'false_positives': 2},
            {'date': '2024-01-11', 'threats': 18, 'false_positives': 3},
            {'date': '2024-01-12', 'threats': 8, 'false_positives': 1},
            {'date': '2024-01-13', 'threats': 22, 'false_positives': 4},
            {'date': '2024-01-14', 'threats': 15, 'false_positives': 2},
            {'date': '2024-01-15', 'threats': data_store.anomalies_detected, 'false_positives': 1}
        ],
        'ai_accuracy': 98.7,
        'response_time_avg': 0.15,  # seconds
        'threats_blocked': 245
    })

@app.route('/api/ai-intelligence', methods=['GET'])
def get_ai_intelligence():
    """Get AI model intelligence"""
    return jsonify({
        'model_performance': {
            'accuracy': 98.7,
            'precision': 96.2,
            'recall': 95.8,
            'f1_score': 96.0
        },
        'training_data': {
            'samples': 125000,
            'last_trained': '2024-01-14T18:30:00Z',
            'training_time': '2.5 hours'
        },
        'anomaly_detection': {
            'true_positives': 89,
            'false_positives': 3,
            'false_negatives': 2
        }
    })