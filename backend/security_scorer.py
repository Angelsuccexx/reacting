# security_scorer.py
import time
from datetime import datetime, timedelta

class SecurityScorer:
    def __init__(self):
        self.metrics = {
            'total_packets': 0,
            'anomalous_packets': 0,
            'blocked_attacks': 0,
            'false_positives': 0
        }
        self.hourly_scores = []
    
    def calculate_security_score(self, recent_threats, network_health):
        # Base score starts at 100
        score = 100
        
        # Deduct for recent threats
        threat_deduction = min(len(recent_threats) * 5, 30)
        score -= threat_deduction
        
        # Deduct for network health issues
        health_deduction = (100 - network_health) // 2
        score -= health_deduction
        
        # Ensure score doesn't go below 0
        score = max(0, min(100, score))
        
        # Determine level
        if score >= 80:
            level = "Excellent"
        elif score >= 60:
            level = "Good" 
        elif score >= 40:
            level = "Fair"
        else:
            level = "Poor"
            
        return {
            "score": int(score),
            "level": level,
            "threats_detected": len(recent_threats),
            "network_health": network_health
        }
    
    def get_recommendations(self, score_data):
        recommendations = []
        
        if score_data['score'] < 70:
            recommendations.append("Increase monitoring on suspicious IP ranges")
        
        if score_data['threats_detected'] > 5:
            recommendations.append("Review and update firewall rules")
            
        if score_data['network_health'] < 80:
            recommendations.append("Perform network infrastructure health check")
            
        return recommendations