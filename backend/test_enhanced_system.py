# test_enhanced_system.py
from app import app, attack_detector, security_scorer, network_topology

def test_enhanced_features():
    print("🧪 Testing Enhanced Cybersecurity Dashboard...")
    
    # Test security scoring
    scorer = security_scorer.SecurityScorer()
    score = scorer.calculate_security_score([], 85)
    print(f"✅ Security Scoring: {score}")
    
    # Test network topology
    topology = network_topology.NetworkTopology()
    health = topology.analyze_network_health()
    print(f"✅ Network Topology: {health}")
    
    print("🎉 Enhanced features ready!")

if __name__ == "__main__":
    test_enhanced_features()