// ESP32-S3-DevKitC-1 (N16R8) + EBYTE E22-900M22S (SX1262) - DIY
//
// Fiacao (E22 pino -> ESP32-S3 GPIO), todos na fileira do 3V3 do DevKit:
//   9  VCC  -> 3V3 (+100uF +100nF junto ao modulo)   NUNCA 5V (max 3,7V)
//   GND     -> GND
//   18 SCK  -> GPIO 12
//   16 MISO -> GPIO 13
//   17 MOSI -> GPIO 11
//   19 NSS  -> GPIO 10
//   15 NRST -> GPIO 9
//   14 BUSY -> GPIO 8
//   13 DIO1 -> GPIO 7
//   6  RXEN -> GPIO 6
//   7  TXEN -> ponte com o pino 8 (DIO2) do proprio E22

// ---------- Botao / tela ----------
#define BUTTON_PIN 0 // botao BOOT do DevKit

#define HAS_SCREEN 0 // sem display por padrao. Para OLED SSD1306 I2C, remova esta linha.

// Barramento I2C (OLED e sensores). Precisa ficar SEMPRE definido: sem isso o
// firmware usa os pinos padrao da placa (GPIO 8/9), que sao o BUSY e o RESET do E22.
#define I2C_SDA 17
#define I2C_SCL 18

// ---------- GPS (opcional) ----------
#define HAS_GPS 0
// Para GPS via UART: troque HAS_GPS para 1 e descomente:
// #define GPS_RX_PIN 15 // ESP RX  <- TX do GPS
// #define GPS_TX_PIN 16 // ESP TX  -> RX do GPS

// ---------- LED RGB da placa (opcional) ----------
// Na maioria dos clones o LED WS2812 esta no GPIO 48 (em alguns, 38).
// #define HAS_NEOPIXEL
// #define NEOPIXEL_COUNT 1
// #define NEOPIXEL_DATA 48
// #define NEOPIXEL_TYPE (NEO_GRB + NEO_KHZ800)

// ---------- LoRa: E22-900M22S (SX1262) ----------
#define USE_SX1262

#define SX126X_CS 10
#define SX126X_SCK 12
#define SX126X_MOSI 11
#define SX126X_MISO 13
#define SX126X_RESET 9
#define SX126X_BUSY 8
#define SX126X_DIO1 7

// Chave de RF: RXEN controlado pelo MCU; TXEN ligado fisicamente ao DIO2,
// que o SX1262 aciona sozinho durante a transmissao.
#define SX126X_RXEN 6
#define SX126X_TXEN RADIOLIB_NC
#define SX126X_DIO2_AS_RF_SWITCH

#define SX126X_DIO3_TCXO_VOLTAGE 1.8 // E22 usa TCXO de 1,8 V alimentado pelo DIO3
#define SX126X_MAX_POWER 22          // E22-900M22S: 22 dBm

// Compatibilidade com a estrutura de variantes do Meshtastic
#define LORA_CS SX126X_CS
#define LORA_SCK SX126X_SCK
#define LORA_MOSI SX126X_MOSI
#define LORA_MISO SX126X_MISO
#define LORA_RESET SX126X_RESET
#define LORA_DIO1 SX126X_DIO1
#define LORA_DIO2 SX126X_BUSY
