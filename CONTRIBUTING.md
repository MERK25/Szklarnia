# Field testing and contributions

Start with the hardware-free monitor. Reproduce the issue and include the browser,
language, ADC value, expected reading and actual reading. For a board, include its
revision and power arrangement. Remove credentials, location and network identifiers.

Useful first contributions:

* Add a regression test for a real probe calibration, including the dry and wet endpoints.
* Compare the ESPHome voltage with an independent reading and document the board revision.
* Test keyboard and screen reader access to the demo and submit a focused improvement.
* Capture an anonymized /data response and test its conversion in the Python bridge.

Run the checks in README.md. Explain the problem and evidence in your pull request.
Keep actuator changes separate from measurement changes. Never commit flash images or secrets.
