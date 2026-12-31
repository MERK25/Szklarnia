# Raspberry Pi 5 gateway

Run python3 pi/bridge.py for sample messages without networking. Demo device IDs
use a demo_ prefix. To read a powered controller, connect Pi Wi-Fi to the ESP32 AP
and use Ethernet for the home LAN. Substitute the actual AP gateway below.

    python3 pi/bridge.py --url http://192.168.4.1/data --device greenhouse1

For delivery install mosquitto-clients, configure an authenticated local broker on
127.0.0.1 and configure mosquitto_pub credentials in its private client config.
Connect Home Assistant's MQTT integration to the same broker with discovery enabled.
Append --publish --loop to the command. Each device needs a unique lowercase ID.
Discovery configurations are retained under homeassistant/sensor. State messages
under szklarnia/greenhouse1 are transient and expire in HA after 95 seconds.
The ESP sleeps outside configuration mode, so gaps are expected. The bridge never
issues control commands. Invalid soil data suppresses that channel until it expires.

## Alternative standalone ESPHome sensor

Use pi/probe.yaml on a separate classic ESP32 with the GPIO34 probe powered
continuously. In pi/secrets.yaml set wifi_ssid, wifi_password and api_key
(a unique base64-encoded 32-byte ESPHome API key). Run esphome config pi/probe.yaml
before flashing. Pair via the Home Assistant ESPHome integration. This path sends
voltage directly via the native API and replaces any sketch on the target board.
