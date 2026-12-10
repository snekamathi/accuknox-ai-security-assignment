import re

server_logs = [
    "192.168.1.15 - Failed login for admin",
    "192.168.1.15 - Failed login for admin",
    "192.168.1.15 - Failed login for admin",
    "10.0.0.22 - GET /search?q=' UNION SELECT username, password FROM users--",
    "172.16.0.8 - GET /dashboard 200 OK",
    "10.0.0.99 - GET /profile?id=<script>alert(1)</script>",
    "10.0.0.50 - GET /files?path=../../etc/passwd",
]

bad_payloads = ["union select", "<script>", "../", "drop table"]

failed_logins = {}
alerts = []

for line in server_logs:
  ip_match = re.search(r"\d+\.\d+\.\d+\.\d+", line)
  ip = ip_match.group(0) if ip_match else "unknown_ip"

  if "Failed login" in line:
    failed_logins[ip] = failed_logins.get(ip, 0) + 1
    if failed_logins[ip] == 3:
      alerts.append(f"[ALERT] Brute force suspected from {ip}")

  lower_line = line.lower()
  for payload in bad_payloads:
    if payload in lower_line:
      alerts.append(f"[ALERT] Malicious payload ({payload}) from {ip}: {line}")

print("--- Security Scan Summary ---")
for item in alerts:
  print(item)
