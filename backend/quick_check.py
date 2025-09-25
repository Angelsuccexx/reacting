# quick_check.py - 30-Second System Check
import requests
import time

def quick_system_check():
    print("⚡ 30-Second System Health Check")
    print("=" * 40)
    
    checks = [
        ("Flask Server Running", lambda: requests.get("http://localhost:5000/api/health").status_code == 200),
        ("ML Models Loaded", lambda: "ml_analysis" in requests.get("http://localhost:5000/api/health").json().get('features', {})),
        ("Packet Capture Ready", lambda: "packet_capture" in requests.get("http://localhost:5000/api/health").json().get('features', {})),
        ("Dashboard Accessible", lambda: requests.get("http://localhost:5000/api/dashboard").status_code == 200),
        ("Real-time Data Flowing", lambda: len(requests.get("http://localhost:5000/api/live-data").json()) > 0)
    ]
    
    all_good = True
    for check_name, check_func in checks:
        try:
            result = check_func()
            status = "✅" if result else "❌"
            print(f"{status} {check_name}")
            if not result:
                all_good = False
        except Exception as e:
            print(f"❌ {check_name} - Error: {e}")
            all_good = False
    
    print("=" * 40)
    if all_good:
        print("🎉 ALL SYSTEMS GO! Your cybersecurity dashboard is fully operational!")
        print("\nNext steps:")
        print("1. Open http://localhost:3000 (frontend) to see the dashboard")
        print("2. Start packet capture: POST /api/start-capture")
        print("3. Monitor real-time threats on the dashboard")
    else:
        print("⚠️  Some issues detected. Run the comprehensive test for details.")
    
    return all_good

if __name__ == "__main__":
    quick_system_check()