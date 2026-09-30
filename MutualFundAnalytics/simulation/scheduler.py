import schedule
import time
from datetime import datetime

def update_nav():
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] NAV update executed")

def daily_report():
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Daily report generated")

# Schedule jobs
schedule.every(10).seconds.do(update_nav)
schedule.every(30).seconds.do(daily_report)

print("Simulation Scheduler Started...")
print("Press Ctrl+C to stop.\n")

while True:
    schedule.run_pending()
    time.sleep(1)