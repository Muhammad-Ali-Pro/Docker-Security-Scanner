import datetime

# Professional Log Analysis Script
# Simulating a banking security environment
log_entries = [
    "2023-10-01 10:00:05 - INFO: User 'admin' successfully authenticated.",
    "2023-10-01 10:05:12 - WARNING: User 'guest' failed password attempt.",
    "2023-10-01 10:10:45 - CRITICAL: Brute-force detected from source IP 192.168.1.50",
    "2023-10-01 10:15:20 - INFO: User 'manager' session started."
]

def run_security_scan():
    print(f"--- Security Scan Execution: {datetime.datetime.now()} ---")
    threat_count = 0
    
    for entry in log_entries:
        # Identifying high-risk keywords for security auditing
        if any(keyword in entry for keyword in ["CRITICAL", "failed", "WARNING"]):
            print(f"[ALERT] Security Incident: {entry}")
            threat_count += 1
            
    print(f"--- Scan Complete. {threat_count} threats flagged for review. ---")

if __name__ == "__main__":
    run_security_scan()
