import re

def analyze_logs(log_text):
    ipv4_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
    timestamp_pattern = r'\b\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\b'
    uppercase_pattern = r'\b[A-Z][A-Z0-9_]+\b'
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'

    ip_addresses = re.findall(ipv4_pattern, log_text)
    print("Найденные IPv4 адреса:")
    for ip in ip_addresses:
        print(f"  {ip}")

    timestamps = re.findall(timestamp_pattern, log_text)
    print("\nНайденные временные метки:")
    for ts in timestamps:
        print(f"  {ts}")

    uppercase_words = re.findall(uppercase_pattern, log_text)
    print("\nНайденные UPPERCASE слова:")
    for word in uppercase_words:
        print(f"  {word}")

    protected_log = re.sub(email_pattern, '[EMAIL PROTECTED]', log_text)
    
    return protected_log

log_example = """
2024-03-20 10:30:45 User LOGIN from 192.168.1.100
2024-03-20 10:31:22 ERROR: Connection timeout from 10.0.0.5
2024-03-20 10:32:15 User john.doe@example.com performed ACTION
2024-03-20 10:33:00 WARNING: High CPU usage detected
SERVER 192.168.1.1 is responding
Contact admin@company.com for issues
"""

protected_log = analyze_logs(log_example)
print("\nЛог с защищенными email:")
print(protected_log)