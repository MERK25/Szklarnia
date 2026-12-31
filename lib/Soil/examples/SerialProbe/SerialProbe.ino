#include <Soil.h>
void setup() { Serial.begin(115200); }
void loop() {
  // Replace endpoints with measurements from your own probe.
  int pct = soilPercent(analogRead(34), 3200, 1400);
  if (pct < 0) Serial.println("Check calibration or sensor");
  else Serial.println(pct);
  delay(2000);
}
