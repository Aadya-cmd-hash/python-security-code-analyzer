# 1. Open and read the log file
with open("sample.log", "r") as file:
    lines = file.readlines()

# 2. Keep track of failed logins per IP address
failed_counts = {}

for line in lines:
    # Only look at lines where a password failed
    if "Failed password" in line:
        # Grab the last word on the line (which is the IP address)
        ip = line.split()[-1]

        # Add 1 to this IP's failure count
        failed_counts[ip] = failed_counts.get(ip,0)+1 
      # 3. Print an alert AND save it to a report file
print("--- SECURITY REPORT ---")
with open("report.txt", "w") as report:
    report.write("=== SECURITY LOG ANALYSIS REPORT ===\n")
    for ip, count in failed_counts.items():
        if count >= 3:
            alert = f"ALERT! Brute-force attack from {ip} ({count} failed attempts)"
            print(alert)
            report.write(alert + "\n")

print("Report saved to report.txt!")