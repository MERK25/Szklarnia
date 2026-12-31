"""Read-only ESP32 to MQTT bridge. Uses a local Mosquitto broker."""
import argparse
import json
import math
import re
import subprocess
import sys
import time
from urllib.request import urlopen

UNITS = {"soil": "%", "temp": "°C", "air_hum": "%", "voltage": "V"}


def normalize(data):
    raw, dry, wet = [data.get(k) for k in ("raw_adc", "air_val", "water_val")]
    state = {}
    if (all(type(v) is int and 0 <= v <= 4095 for v in (raw, dry, wet))
            and dry != wet and 100 <= raw <= 4000):
        pct = math.floor(100 * (raw - dry) / (wet - dry) + 0.5)
        state["soil"] = min(100, max(0, pct))
    for key, low, high in (("temp", -50, 85), ("air_hum", 0, 100), ("voltage", 0, 60)):
        value = data.get(key)
        if type(value) in (float, int) and low <= value <= high:
            state[key] = value
    return state


def messages(device, state):
    for key, unit in UNITS.items():
        name = f"szklarnia_{device}_{key}"
        topic = f"szklarnia/{device}/{key}"
        yield f"homeassistant/sensor/{name}/config", json.dumps({
            "name": name.replace("_", " "), "unique_id": name,
            "state_topic": topic, "unit_of_measurement": unit,
            "expire_after": 95}), True
        if key in state:
            yield topic, str(state[key]), False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", help="Full ESP32 /data URL")
    parser.add_argument("--device", default="house1")
    parser.add_argument("--publish", action="store_true")
    parser.add_argument("--loop", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch("[a-z0-9_]+", args.device):
        parser.error("Use lowercase letters, digits or underscores")
    device = args.device if args.url else "demo_" + args.device
    while True:
        try:
            if args.url:
                with urlopen(args.url, timeout=6) as response:
                    data = json.loads(response.read(65536))
                if not isinstance(data, dict):
                    raise ValueError("Expected a sensor object")
            else:
                data = dict(raw_adc=2300, air_val=3200, water_val=1400,
                            temp=23.5, air_hum=61, voltage=12.4)
            for topic, value, retain in messages(device, normalize(data)):
                if args.publish:
                    subprocess.run(["mosquitto_pub", "-h", "127.0.0.1",
                                    "-t", topic, "-m", value] + (["-r"] if retain else []),
                                   check=True, timeout=6)
                else:
                    print(topic, value)
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            if not args.loop:
                raise
            print(error, file=sys.stderr)
        if not args.loop:
            return
        time.sleep(30)


if __name__ == "__main__":
    main()
