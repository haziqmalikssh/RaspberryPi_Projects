import subprocess
import time
from datetime import datetime, timedelta

# === CONFIGURATION ===
START_HOUR = 8      # charging allowed from 08:00
END_HOUR = 22       # charging allowed until 22:00
CHARGE_DURATION_MIN = 90  # max charge duration per session (minutes)
CHECK_INTERVAL = 30       # how often to check status (seconds)

# === USB CONTROL ===
def turn_usb_power_off():
    subprocess.run(["sudo", "uhubctl", "-l", "1-1", "-a", "0"], check=True)
    print(" USB power OFF")

def turn_usb_power_on():
    subprocess.run(["sudo", "uhubctl", "-l", "1-1", "-a", "1"], check=True)
    print(" USB power ON")

# === SMART CHARGING ===
def smart_charging_loop():
    charging = False
    charge_end_time = None

    while True:
        now = datetime.now()
        hour = now.hour

        # Check if within allowed time window
        if START_HOUR <= hour < END_HOUR:
            if not charging:
                print(" Allowed time window reached. Starting new charging session.")
                turn_usb_power_on()
                charge_end_time = now + timedelta(minutes=CHARGE_DURATION_MIN)
                charging = True

            # Stop charging after duration
            if charging and now >= charge_end_time:
                print(" Charging duration reached. Stopping charge.")
                turn_usb_power_off()
                charging = False
                charge_end_time = None

        else:
            # Outside allowed hours — ensure power is off
            if charging:
                print(" Outside allowed hours. Turning off USB power.")
                turn_usb_power_off()
                charging = False
                charge_end_time = None

        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    print(" Smart Charger started...")
    smart_charging_loop()
