#include <Wire.h>

#define ADDR  0x5A
#define OBJ   0x07
#define AMB   0x06

float readTemp(uint8_t reg) {
  Wire.beginTransmission(ADDR);
  Wire.write(reg);
  Wire.endTransmission(false);
  Wire.requestFrom(ADDR, 3);

  uint8_t lo = Wire.read();
  uint8_t hi = Wire.read();
  Wire.read();

  return ((hi << 8) | lo) * 0.02 - 273.15;
}

void setup() {
  Serial.begin(9600);
  Wire.begin();
}

void loop() {
  float temp = readTemp(OBJ);  // 물체 온도 측정

  
  Serial.println(temp);
  

  delay(1000);
}