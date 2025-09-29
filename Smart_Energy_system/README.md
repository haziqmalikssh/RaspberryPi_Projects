# Smart USB Charger / Energy Management System

This project lets a Raspberry Pi control USB power intelligently using Python and `uhubctl`. It can turn USB power ON/OFF based on time of day and a maximum charging duration per session.

## Requirements

### Hardware
- Raspberry Pi 3B / 3B+ / 4B
- Phone or USB-powered device

## Demo

Watch the Smart USB Charger in action:

[![Smart USB Charger Demo](https://img.youtube.com/vi/aEwXPacLjM0/0.jpg)](https://youtu.be/aEwXPacLjM0)

*Click the image above to watch the video demonstration*

### Software / Libraries
- Raspberry Pi OS (Lite or Desktop)
- Python 3
- uhubctl (USB power control)
- Optional Python library: `schedule` (for advanced scheduling)

## Installation

Install required packages:

```bash
sudo apt update
sudo apt install python3 python3-pip uhubctl -y
pip3 install schedule
```

## Usage

1. Save `smart_charger.py` on the Pi, e.g., `~/Documents/smart_charger.py`
2. Run the script:

```bash
sudo python3 ~/Documents/smart_charger.py
```

### Script Behavior

- Turns USB power ON only during allowed hours (`START_HOUR` – `END_HOUR`)
- Turns USB power OFF after a set duration (`CHARGE_DURATION_MIN`)
- Repeats checks every `CHECK_INTERVAL` seconds

## Configuration

Edit these variables inside the script:

```python
START_HOUR = 8           # start charging (24h format)
END_HOUR = 22            # stop charging (24h format)
CHARGE_DURATION_MIN = 90 # max charging duration per session (minutes)
CHECK_INTERVAL = 30      # seconds between checks
```

## Notes / Safety

**Important Safety Information:**

- USB ports are controlled together, not individually
- Always test with a small device first; do not power devices directly from GPIO
- Run with `sudo` to allow USB power control

