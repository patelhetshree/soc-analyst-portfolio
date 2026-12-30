
import csv
from collections import defaultdict
from datetime import datetime, timedelta

LOG_FILE = "sample-authentication-logs.csv"
THRESHOLD = 5
WINDOW_MINUTES = 5

failed_logins = defaultdict(list)

with open(LOG_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["Status"].lower() == "failed":
            timestamp = datetime.strptime(
                row["Timestamp"], "%Y-%m-%d %H:%M:%S"
            )

            key = (row["Username"], row["SourceIP"])
            failed_logins[key].append(timestamp)

print("=== Authentication Log Analysis ===")

for (username, source_ip), timestamps in failed_logins.items():
    timestamps.sort()

    for i, start_time in enumerate(timestamps):
        end_time = start_time + timedelta(minutes=WINDOW_MINUTES)

        attempts = [
            t for t in timestamps[i:]
            if t <= end_time
        ]

        if len(attempts) >= THRESHOLD:
            print("ALERT: Possible brute-force activity")
            print(f"Username: {username}")
            print(f"Source IP: {source_ip}")
            print(f"Failed attempts: {len(attempts)}")
            print(f"Time window: {WINDOW_MINUTES} minutes")
            print("------------------------------")
            break
