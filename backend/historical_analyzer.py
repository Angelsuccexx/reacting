# historical_analyzer.py
import json
import datetime
from collections import defaultdict

class HistoricalAnalyzer:
    def __init__(self):
        self.daily_stats = defaultdict(lambda: defaultdict(int))
    
    def record_event(self, event_type, severity="MEDIUM"):
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        self.daily_stats[today][event_type] += 1
        self.daily_stats[today]["total"] += 1
        self._save_stats()
    
    def get_30_day_report(self):
        dates = sorted(self.daily_stats.keys())[-30:]
        return {
            "dates": dates,
            "attacks_per_day": [self.daily_stats[date]["total"] for date in dates],
            "top_threats": self._get_top_threats(),
            "risk_trend": self._calculate_risk_trend()
        }