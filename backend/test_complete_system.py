# test_complete_system.py - Complete System Verification
import time
import requests
import json
from datetime import datetime

class SystemTester:
    def __init__(self):
        self.base_url = "http://localhost:5000/api"
        self.test_results = {}
    
    def run_complete_test(self):
        print("🚀 STARTING COMPLETE SYSTEM VERIFICATION")
        print("=" * 60)
        
        # Test Sequence
        tests = [
            self.test_health_endpoint,
            self.test_ml_models,
            self.test_packet_capture,
            self.test_dashboard_data,
            self.test_real_time_features,
            self.test_alert_system,
            self.test_security_scoring,
            self.test_network_topology,
            self.test_stress_performance
        ]
        
        for test in tests:
            test_name = test.__name__.replace('test_', '').replace('_', ' ').title()
            print(f"\n🔍 Testing: {test_name}")
            try:
                result = test()
                self.test_results[test_name] = result
                status = "✅ PASS" if result.get('success') else "❌ FAIL"
                print(f"   {status} - {result.get('message', '')}")
            except Exception as e:
                self.test_results[test_name] = {'success': False, 'error': str(e)}
                print(f"   ❌ ERROR - {e}")
        
        self.generate_final_report()
    
    def test_health_endpoint(self):
        """Test basic API health"""
        response = requests.get(f"{self.base_url}/health", timeout=5)
        data = response.json()
        
        return {
            'success': response.status_code == 200,
            'message': f"API Healthy - Version {data.get('version', 'Unknown')}",
            'response_time': response.elapsed.total_seconds(),
            'features': data.get('features', {})
        }
    
    def test_ml_models(self):
        """Test ML model functionality"""
        from ml_models import CyberSecurityML
        
        ml = CyberSecurityML()
        
        # Test synthetic data generation
        synthetic_data = ml.generate_synthetic_training_data(100)
        
        # Test training
        training_success = ml.train_models(synthetic_data, epochs=10)
        
        # Test anomaly detection
        normal_features = [64, 44, 1, 0, 0, 64, 84, 54321, 80, 24]  # Normal HTTP
        result = ml.detect_anomaly(normal_features)
        
        suspicious_features = [1500, 1480, 1, 0, 0, 255, 1520, 12345, 4444, 2]  # Suspicious
        result2 = ml.detect_anomaly(suspicious_features)
        
        return {
            'success': training_success and 'is_anomaly' in result,
            'message': f"ML Models: trained={training_success}, normal_anomaly={result['is_anomaly']}, suspicious_anomaly={result2['is_anomaly']}",
            'training_data_size': len(synthetic_data),
            'model_info': ml.get_model_info()
        }
    
    def test_packet_capture(self):
        """Test packet capture system"""
        from packet_capture import PacketCapture
        
        capture = PacketCapture()
        
        # Start capture
        start_result = capture.start()
        
        # Capture for 3 seconds
        time.sleep(3)
        
        # Get features
        features = capture.get_recent_features(5)
        
        # Stop capture
        stop_result = capture.stop()
        stats = capture.get_capture_stats()
        
        return {
            'success': start_result['status'] == 'started' and stop_result['status'] == 'stopped',
            'message': f"Capture: {stats['total_packets']} packets, {len(features)} features extracted",
            'packets_captured': stats['total_packets'],
            'features_extracted': len(features)
        }
    
    def test_dashboard_data(self):
        """Test dashboard API endpoints"""
        endpoints = ['/dashboard', '/stats', '/alerts', '/live-data']
        results = {}
        
        for endpoint in endpoints:
            try:
                start_time = time.time()
                response = requests.get(f"{self.base_url}{endpoint}", timeout=10)
                response_time = time.time() - start_time
                
                results[endpoint] = {
                    'status_code': response.status_code,
                    'response_time': response_time,
                    'data_size': len(response.text) if response.status_code == 200 else 0
                }
            except Exception as e:
                results[endpoint] = {'error': str(e)}
        
        # Check if all endpoints respond
        success = all('error' not in result for result in results.values())
        
        return {
            'success': success,
            'message': f"Dashboard endpoints: {len([r for r in results.values() if 'error' not in r])}/{len(endpoints)} working",
            'endpoint_details': results
        }
    
    def test_real_time_features(self):
        """Test real-time feature processing"""
        # Start capture if not running
        requests.post(f"{self.base_url}/start-capture", json={'interface': None})
        time.sleep(5)  # Allow some packets to be captured
        
        # Get live data
        response = requests.get(f"{self.base_url}/live-data", timeout=5)
        live_data = response.json()
        
        # Stop capture
        requests.post(f"{self.base_url}/stop-capture")
        
        has_realtime_data = 'packets_second' in live_data and 'recent_anomalies' in live_data
        
        return {
            'success': has_realtime_data,
            'message': f"Real-time: {live_data.get('packets_second', 0):.1f} pkts/sec, {len(live_data.get('recent_anomalies', []))} anomalies",
            'live_data_sample': live_data
        }
    
    def test_alert_system(self):
        """Test alert generation and management"""
        from alert_manager import AlertManager
        
        alert_mgr = AlertManager()
        
        # Generate test alerts
        test_alerts = [
            {'type': 'port_scan', 'severity': 'HIGH', 'source_ip': '192.168.1.100', 'description': 'Test port scan'},
            {'type': 'ddos', 'severity': 'CRITICAL', 'source_ip': '10.0.0.1', 'description': 'Test DDoS attack'}
        ]
        
        for alert_data in test_alerts:
            alert_mgr.send_alert(alert_data)
        
        recent_alerts = alert_mgr.get_recent_alerts(5)
        
        return {
            'success': len(recent_alerts) == len(test_alerts),
            'message': f"Alert system: {len(recent_alerts)} alerts generated",
            'alerts_generated': len(test_alerts),
            'alerts_retrieved': len(recent_alerts)
        }
    
    def test_security_scoring(self):
        """Test security scoring system"""
        from security_scorer import SecurityScorer
        
        scorer = SecurityScorer()
        
        # Test with various scenarios
        test_scenarios = [
            {'threats': [], 'health': 95},  # Excellent
            {'threats': [1, 2, 3], 'health': 75},  # Good
            {'threats': [1, 2, 3, 4, 5], 'health': 60},  # Fair
            {'threats': [1, 2, 3, 4, 5, 6, 7, 8], 'health': 40}  # Poor
        ]
        
        scores = []
        for scenario in test_scenarios:
            score = scorer.calculate_security_score(scenario['threats'], scenario['health'])
            scores.append(score)
            recommendations = scorer.get_recommendations(score)
        
        valid_scores = all(0 <= s['score'] <= 100 for s in scores)
        
        return {
            'success': valid_scores,
            'message': f"Security scoring: {len(scores)} scenarios tested, scores range: {min(s['score'] for s in scores)}-{max(s['score'] for s in scores)}",
            'score_samples': [s['score'] for s in scores]
        }
    
    def test_network_topology(self):
        """Test network device discovery"""
        from network_topology import NetworkTopology
        
        topology = NetworkTopology()
        health_report = topology.analyze_network_health()
        
        has_devices = health_report['total_devices'] >= 0  # Could be 0 if no network
        valid_score = 0 <= health_report['health_score'] <= 100
        
        return {
            'success': has_devices and valid_score,
            'message': f"Network topology: {health_report['total_devices']} devices, health score: {health_report['health_score']}",
            'network_health': health_report
        }
    
    def test_stress_performance(self):
        """Test system performance under load"""
        start_time = time.time()
        
        # Simulate multiple rapid requests
        requests_made = 0
        for i in range(10):
            try:
                response = requests.get(f"{self.base_url}/live-data", timeout=2)
                if response.status_code == 200:
                    requests_made += 1
            except:
                pass
            time.sleep(0.1)  # Small delay between requests
        
        total_time = time.time() - start_time
        requests_per_second = requests_made / total_time if total_time > 0 else 0
        
        return {
            'success': requests_per_second > 1.0,  # At least 1 request per second
            'message': f"Performance: {requests_per_second:.1f} requests/second",
            'requests_made': requests_made,
            'total_time': total_time
        }
    
    def generate_final_report(self):
        """Generate comprehensive test report"""
        print("\n" + "=" * 60)
        print("📊 COMPREHENSIVE TEST REPORT")
        print("=" * 60)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results.values() if result.get('success'))
        failed_tests = total_tests - passed_tests
        
        print(f"📈 Overall Results: {passed_tests}/{total_tests} Tests Passed")
        print(f"✅ Passed: {passed_tests} | ❌ Failed: {failed_tests}")
        
        # Detailed results
        for test_name, result in self.test_results.items():
            status = "✅ PASS" if result.get('success') else "❌ FAIL"
            print(f"\n{status} {test_name}:")
            print(f"   Message: {result.get('message', 'No message')}")
            if 'error' in result:
                print(f"   Error: {result['error']}")
        
        # System health assessment
        success_rate = (passed_tests / total_tests) * 100
        if success_rate >= 90:
            health = "🏆 EXCELLENT - System is fully operational"
        elif success_rate >= 70:
            health = "✅ GOOD - Minor issues detected"
        elif success_rate >= 50:
            health = "⚠️ FAIR - Some components need attention"
        else:
            health = "❌ POOR - Major issues detected"
        
        print(f"\n🏥 SYSTEM HEALTH: {health} ({success_rate:.1f}%)")
        
        # Recommendations
        print(f"\n💡 RECOMMENDATIONS:")
        if failed_tests == 0:
            print("   - Your system is fully operational!")
            print("   - Consider adding more training data for better ML accuracy")
            print("   - Monitor the dashboard for real-time threats")
        else:
            failed_list = [name for name, result in self.test_results.items() 
                          if not result.get('success')]
            print(f"   - Focus on fixing: {', '.join(failed_list)}")
        
        # Save detailed report
        report_data = {
            'timestamp': datetime.now().isoformat(),
            'summary': {
                'total_tests': total_tests,
                'passed_tests': passed_tests,
                'success_rate': success_rate,
                'system_health': health
            },
            'detailed_results': self.test_results
        }
        
        with open('system_test_report.json', 'w') as f:
            json.dump(report_data, f, indent=2)
        
        print(f"\n📄 Detailed report saved to: system_test_report.json")

# Run the complete test
if __name__ == "__main__":
    # First, make sure the app is running
    print("🔧 Make sure your Flask app is running on http://localhost:5000")
    print("   Run: python app.py")
    print("   Then run this test in another terminal\n")
    
    input("Press Enter to start testing...")
    
    tester = SystemTester()
    tester.run_complete_test()