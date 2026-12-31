# Bench setup

Use a spare classic ESP32 DevKit. Keep actuators, battery and mains equipment disconnected.
The historic pin assignments below are a signal map, not a validated power circuit.
The relay output is held LOW. An active-low driver may energize at LOW.

| Signal | GPIO | Bench connection |
|---|---|---|
| Soil analog output | 34 | 3.3 V-compatible probe, common GND |
| Config / manual | 13 / 27 | Momentary switches to GND, internal pull-ups |
| Float | 32 | Dry contact to GND |
| BME280 | 21 / 22 | SDA / SCL on generic ESP32, address 0x76 |
| DS18B20 | 4 | Data with 4.7 kΩ pull-up to 3.3 V |
| Light / battery ADC | 33 / 35 | Leave unconnected until conditioned and verified |
| Ultrasonic TRIG / ECHO | 5 / 18 | Leave disconnected, 5 V echo requires level conversion |
| Sensor enable | 26 | Logic enable only |
| Pump / vent | 25 / 19 | Leave disconnected |

Minimal wiring: ESP32 3V3 → compatible probe VCC, GND → probe GND,
probe OUT → GPIO34. Use only a probe with output within the board ADC range.
Unconnected channels may report plausible but invalid numbers. GPIO5 is a boot strap.
Do not connect a battery directly to an ADC.

## Planning worksheet

Illustrative allowances in PLN, not supplier quotes. One each: classic ESP32 board
40, probe 20, USB data cable 10, jumper wires and pushbutton 10. Basic total 80.
Optional BME280 30 and DS18B20 with resistor 15 bring the example to 125.
Excludes Raspberry Pi, delivery, enclosure, hydraulic parts and power electronics.

## Build and inspect

1. Install PlatformIO Core and Python 3. Run python3 prepare.py to generate a private
   firmware/bench/secrets.h and stage monitor.html. Keep the generated files private.
2. Run python3 prepare.py --build with the default PlatformIO home. This requests
   both firmware and LittleFS and creates a local installer from their partition table.
   If a build fails, stop. No board image is supplied or validated here.
3. For an optional browser installation serve only the private output directory with
   python3 -m http.server 8080 --bind 127.0.0.1 --directory .local-install
   and open http://localhost:8080 in desktop Chrome or Edge. It loads ESP Web Tools
   from unpkg. The generated images contain the lab AP password. Never publish them.
   Alternatively use pio run -t upload then pio run -t uploadfs on a spare board.
4. After the controller enters deep sleep, briefly ground GPIO13 to wake into
   configuration mode. Join Szklarnia-Lab with the locally generated password.
   Open the AP gateway address and verify /data. The session can time out after
   five minutes. Reconnect after waking. Do not expose this HTTP network publicly.
5. Record board revision, ADC endpoints, reference measurements and missing sensors.
   Check outputs with a meter only. The monitor uses stored calibration or defaults
   3200/1500. Demo endpoints are 3200/1400. Live calibration writes are disabled.
