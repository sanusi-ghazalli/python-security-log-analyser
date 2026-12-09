
failed_attempts = {}

# Open the sample log file
with open("logs/sample_logs.txt", "r") as file:
    for line in file:

        # Separate the log information
        parts = line.strip().split(",")

        # Extract IP address and login status
        ip_address = parts[1]
        status = parts[2]

        # Count failed login attempts
        if status == "FAILED":

            if ip_address not in failed_attempts:
                failed_attempts[ip_address] = 0

            failed_attempts[ip_address] += 1


# Display suspicious activity
print("SECURITY ANALYSIS REPORT")
print("------------------------")

for ip_address in failed_attempts:

    if failed_attempts[ip_address] >= 3:
        print(
            ip_address,
            "-",
            failed_attempts[ip_address],
            "failed attempts"
        )

