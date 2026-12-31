# Szklarnia Pro | OpenGreenhouse lab

Explore a greenhouse controller without a pump, an account or even an ESP32.
Open **monitor.html** locally, select PL or EN and move the raw ADC slider.
At 2300 the demo reads 50%. Move it to zero to see the disconnected state.

**Po polsku:** Otwórz monitor.html w przeglądarce i wybierz PL. Pełny panel demonstracyjny jest w index.html. Wersja laboratoryjna nie służy do sterowania pompą.

| Entry point | What to expect |
|---|---|
| [Monitor](monitor.html) | English/Polish read-only display. Use ?demo on a web server. |
| [Full panel](index.html) | Original Polish profiles, history, alarms and CSV demo. Open as a file or use localhost/index.html?demo. |
| [Arduino sensor library](lib/Soil) | Standalone calibration with a serial example. |
| [Bench guide](docs/bench.md) | Pin assignments, parts, local build and test checklist. |
| [Raspberry Pi](docs/pi.md) | MQTT discovery for Home Assistant and a separate ESPHome probe. |

## Compatibility

This branch adapts [the earlier sketch](https://github.com/MERK25/Szklarnia/blob/81cbfb55234085e804f67438d883c71a7bbabfda/szklarnia.ino)
for **bench testing only**. Its LittleFS page is monitor.html. It serves GET /data
during the configuration window. The full panel expects additional routes including
/getProfiles, /getHistory and /getAlarms. Its demo uses simulated data. Do not pair
it with the bench sketch for live controls. Wi-Fi setup, pump commands and OTA
updates over HTTP are intentionally excluded from the bench API. Historical decisions
and counters may describe simulated pump events even though the relay stays LOW.

## Verify locally

From the repository root with Python 3.10+, Node 18+ and g++:

    python3 tests/check.py
    node tests/monitor.cjs
    python3 pi/bridge.py

Optional end-to-end check with Python Playwright and its Chromium installed:
run python3 tests/browser.py. Board compilation and physical verification remain pending.

## Reuse and contributions

Copy lib/Soil into the Arduino sketchbook libraries directory to evaluate the
[example](lib/Soil/examples/SerialProbe/SerialProbe.ino). The input is a 12-bit
ADC count and measured dry and wet endpoints. Both polarities work. The result is a
relative 0–100 index, not volumetric water content. A result of -1 means unavailable.
The 100–4000 guard is a heuristic and cannot detect every wiring fault.

See [contribution ideas](CONTRIBUTING.md). The repository owner still needs to
choose a distribution license and check third-party assets before package publication.
