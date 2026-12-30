// ESP32 klasik, BOOT aktif LOW. Kirim hanya saat tombol dilepas.
constexpr int BOOT_PIN = 0;
bool raw = HIGH, stable = HIGH;
uint32_t changed = 0, started = 0, heartbeat = 0;

void setup() {
  pinMode(BOOT_PIN, INPUT_PULLUP);
  Serial.begin(115200);
}
void loop() {
  uint32_t now = millis();
  bool sample = digitalRead(BOOT_PIN);
  if (sample != raw) {
    raw = sample;
    changed = now;
  }
  if (raw != stable && now - changed >= 30) {
    stable = raw;
    if (!stable) started = now;
    else if (now - started >= 50) {
      Serial.print("CALL:");
      Serial.println(now - started);
    }
  }
  if (now - heartbeat >= 1000) {
    heartbeat = now;
    Serial.println("PING");
  }
  delay(2);
}
