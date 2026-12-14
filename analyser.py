
# PROJECT 001: PYTHON SECURITY LOG ANALYSER

# Detection setting
threshold = 4

# Reset analysis statistics
failed_attempts = {}
total_logins = 0
successful_logins = 0
failed_logins = 0
valid_logs = 0
invalid_logs = 0

# Store validation statistics
valid_logs = 0
invalid_logs = 0

# Reset analysis statistics
failed_attempts = {}
total_logins = 0
successful_logins = 0
failed_logins = 0
valid_logs = 0
invalid_logs = 0

# Read the sample log file
print("Starting invalid_logs:", invalid_logs)

with open("/content/test_logs.txt", "r") as file:
    for line in file:
        parts = line.strip().split(",")

        # Validate log entry
        if len(parts) != 3:
            invalid_logs += 1
            continue

        ip_address = parts[1].strip()
        status = parts[2].strip()

        if not ip_address:
            invalid_logs += 1
            continue

        elif status not in ["SUCCESS", "FAILED"]:
            invalid_logs += 1
            continue

        else:
            valid_logs += 1

        # Count valid login attempts
        total_logins += 1

        if status == "SUCCESS":
            successful_logins += 1

        elif status == "FAILED":
            failed_logins += 1

            if ip_address not in failed_attempts:
                failed_attempts[ip_address] = 0

            failed_attempts[ip_address] += 1

print("Ending invalid_logs:", invalid_logs)

# Prepare the security report
report = []

report.append("SECURITY ANALYSIS REPORT")
report.append("========================")
report.append(f"Detection threshold: {threshold}")
report.append(f"Valid log entries: {valid_logs}")
report.append(f"Invalid log entries: {invalid_logs}")
report.append("")
report.append(f"Total login attempts: {total_logins}")
report.append(f"Successful logins: {successful_logins}")
report.append(f"Failed logins: {failed_logins}")
report.append("")
report.append("SUSPICIOUS IP ADDRESSES")
report.append("-----------------------")

suspicious_count = 0

for ip_address in failed_attempts:
    count = failed_attempts[ip_address]

    if count >= threshold:
        suspicious_count += 1
        report.append(
            f"{ip_address} - {count} failed attempts"
        )

if suspicious_count == 0:
    report.append("No suspicious activity detected.")

report.append("")
report.append(
    f"Total suspicious IP addresses: {suspicious_count}"
)

# Display the report
for line in report:
    print(line)

# Save the report
with open("/content/report.txt", "w") as file:
    for line in report:
        file.write(line + "\n")

print("\nReport saved successfully!")
