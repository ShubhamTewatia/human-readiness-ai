import time
import random
import csv
from datetime import datetime

print("Reaction Time Test")
print("Press ENTER as soon as you see 'GO!'")
print("Press Ctrl+C to exit.\n")

file_name = "reaction_data.csv"

# Create CSV file with headers if not exists
try:
    with open(file_name, "x", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "reaction_time_seconds"])
except FileExistsError:
    pass

while True:
    wait_time = random.uniform(2, 5)
    time.sleep(wait_time)

    print("GO!")
    start_time = time.time()

    input()  # Wait for ENTER
    reaction_time = time.time() - start_time

    print(f"Your reaction time: {reaction_time:.3f} seconds\n")

    with open(file_name, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now(), reaction_time])
