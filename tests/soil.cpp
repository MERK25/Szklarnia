#include "Soil.h"
#include <iostream>
int main() {
  int raw, dry, wet;
  while (std::cin >> raw >> dry >> wet)
    std::cout << soilPercent(raw, dry, wet) << '\n';
}
