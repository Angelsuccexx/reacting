# geo_mapper.py
import geoip2.database
from collections import defaultdict

class GeoThreatMapper:
    def __init__(self):
        try:
            self.reader = geoip2.database.Reader('GeoLite2-City.mmdb')
        except:
            self.reader = None
        
        self.attack_sources = defaultdict(int)
    
    def ip_to_location(self, ip_address):
        if not self.reader:
            return {"country": "Unknown", "city": "Unknown"}
        
        try:
            response = self.reader.city(ip_address)
            return {
                "country": response.country.name,
                "city": response.city.name,
                "lat": response.location.latitude,
                "lng": response.location.longitude
            }
        except:
            return {"country": "Unknown", "city": "Unknown"}
    
    def update_attack_map(self, source_ip, attack_type):
        location = self.ip_to_location(source_ip)
        self.attack_sources[location['country']] += 1
        return location