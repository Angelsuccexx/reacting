# alert_manager.py - Corrected version
import json
import datetime
from collections import deque
from email.mime.text import MIMEText
import smtplib

class AlertManager:
    def __init__(self):
        self.alert_history = deque(maxlen=1000)  # Keep last 1000 alerts
        self.alert_levels = {
            "LOW": {"sound": False, "popup": True},
            "MEDIUM": {"sound": True, "popup": True, "email": False},
            "HIGH": {"sound": True, "popup": True, "email": True, "log": True},
            "CRITICAL": {"sound": True, "popup": True, "email": True, "log": True, "sms": False}
        }
    
    def send_alert(self, alert_data):
        """Create and store a security alert"""
        alert_id = len(self.alert_history) + 1
        timestamp = datetime.datetime.now().isoformat()
        
        alert = {
            "id": alert_id,
            "timestamp": timestamp,
            "type": alert_data.get("type", "unknown"),
            "severity": alert_data.get("severity", "MEDIUM"),
            "source_ip": alert_data.get("source_ip", "unknown"),
            "description": alert_data.get("description", "No description"),
            "action_taken": alert_data.get("action", "logged"),
            "status": "active"
        }
        
        # Store alert
        self.alert_history.append(alert)
        
        # Apply alert level actions
        self._apply_alert_actions(alert)
        
        print(f"🚨 ALERT #{alert_id}: {alert['type']} - {alert['severity']} severity")
        return alert
    
    def _apply_alert_actions(self, alert):
        """Apply actions based on alert severity"""
        level_config = self.alert_levels.get(alert["severity"], {})
        
        if level_config.get("sound"):
            self._trigger_alert_sound(alert)
        
        if level_config.get("email"):
            self._send_email_alert(alert)
    
    def _trigger_alert_sound(self, alert):
        """Trigger alert sound (placeholder for actual sound)"""
        # In a real system, this would play an alert sound
        print(f"🔊 Alert sound triggered for {alert['type']}")
    
    def _send_email_alert(self, alert):
        """Send email alert (placeholder implementation)"""
        # This is a placeholder - in production, you'd integrate with an email service
        print(f"📧 Email alert prepared for {alert['type']}")
        # Actual email implementation would go here
    
    def get_recent_alerts(self, count=10):
        """Get most recent alerts"""
        return list(self.alert_history)[-count:]
    
    def get_alerts_by_severity(self, severity):
        """Get alerts filtered by severity"""
        return [alert for alert in self.alert_history if alert["severity"] == severity]
    
    def acknowledge_alert(self, alert_id):
        """Mark an alert as acknowledged"""
        for alert in self.alert_history:
            if alert["id"] == alert_id:
                alert["status"] = "acknowledged"
                return True
        return False
    
    def get_alert_stats(self):
        """Get alert statistics"""
        alerts = list(self.alert_history)
        severities = {}
        
        for alert in alerts:
            severity = alert["severity"]
            severities[severity] = severities.get(severity, 0) + 1
        
        return {
            "total_alerts": len(alerts),
            "active_alerts": len([a for a in alerts if a["status"] == "active"]),
            "by_severity": severities,
            "today_alerts": len([a for a in alerts if a["timestamp"].startswith(datetime.datetime.now().date().isoformat())])
        }