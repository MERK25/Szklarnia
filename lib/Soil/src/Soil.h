#pragma once
#include <math.h>
// 12-bit ADC. Return -1 for a disconnected probe or invalid endpoints.
inline int soilPercent(int raw, int dry, int wet) {
  if (raw < 100 || raw > 4000 || dry < 0 || wet < 0 ||
      dry > 4095 || wet > 4095 || dry == wet) return -1;
  double value = 100.0 * (raw - dry) / (wet - dry);
  return value <= 0 ? 0 : value >= 100 ? 100 : (int)floor(value + 0.5);
}
