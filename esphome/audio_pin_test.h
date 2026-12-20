// =============================================================================
//  Audio-Pin-Test fuer den NS4168 am Guition ESP32-S3-4848S040
//
//  Probiert alle 6 Zuordnungen von GPIO1, GPIO2, GPIO40 auf BCLK / LRCLK / DATA
//  durch. Dafuer wird der I2S-Treiber von ESP-IDF direkt benutzt, weil
//  ESPHomes i2s_audio die Pins nur beim Kompilieren festlegt.
//
//  Ton: 1 kHz Sinus, 250 ms an / 250 ms aus (2 Hz), 10 % Aussteuerung,
//  gleicher Inhalt auf linkem und rechtem Kanal, 16 kHz, 16 bit.
// =============================================================================
#pragma once

#include <cmath>
#include <cstring>
#include <string>
#include "driver/i2s_std.h"
#include "driver/gpio.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esphome/core/log.h"

namespace audio_pin_test {

static const char *const TAG = "audio_pin_test";

static const int PINS[3] = {1, 2, 40};
// Reihenfolge je Zeile: Index in PINS fuer BCLK, LRCLK, DATA
static const int KOMBI[6][3] = {
    {0, 1, 2},  // 1: BCLK=1  LRCLK=2  DATA=40  (urspruengliche Annahme)
    {1, 0, 2},  // 2: BCLK=2  LRCLK=1  DATA=40  (Versuche 2-4)
    {0, 2, 1},  // 3: BCLK=1  LRCLK=40 DATA=2
    {2, 0, 1},  // 4: BCLK=40 LRCLK=1  DATA=2
    {1, 2, 0},  // 5: BCLK=2  LRCLK=40 DATA=1
    {2, 1, 0},  // 6: BCLK=40 LRCLK=2  DATA=1
};

static constexpr int RATE = 16000;
static constexpr int BLOCK = 160;  // 10 ms

static i2s_chan_handle_t tx = nullptr;
static TaskHandle_t task = nullptr;
static volatile bool laeuft = false;

static void alle_pins_ruhig() {
  // Alle drei Leitungen als Ausgang auf LOW - kein Takt, kein Gleichanteil
  for (int p : PINS) {
    gpio_reset_pin((gpio_num_t) p);
    gpio_set_direction((gpio_num_t) p, GPIO_MODE_OUTPUT);
    gpio_set_level((gpio_num_t) p, 0);
  }
}

static void ton_task(void *) {
  static int16_t buf[2 * BLOCK];
  uint32_t n = 0;
  while (true) {
    if (!laeuft || tx == nullptr) {
      vTaskDelay(pdMS_TO_TICKS(10));
      continue;
    }
    for (int i = 0; i < BLOCK; i++) {
      const uint32_t t = n + i;
      const bool an = (t % (RATE / 2)) < (RATE / 4);  // 250 ms an, 250 ms aus
      const float s = an ? 0.10f * sinf(2.0f * (float) M_PI * 1000.0f * t / RATE) : 0.0f;
      const int16_t v = (int16_t) (s * 32767.0f);
      buf[2 * i] = v;      // links
      buf[2 * i + 1] = v;  // rechts
    }
    n += BLOCK;
    size_t geschrieben = 0;
    i2s_channel_write(tx, buf, sizeof(buf), &geschrieben, pdMS_TO_TICKS(100));
  }
}

static void gpio_config_fuer(int k, i2s_std_gpio_config_t &g) {
  memset(&g, 0, sizeof(g));
  g.mclk = I2S_GPIO_UNUSED;
  g.bclk = (gpio_num_t) PINS[KOMBI[k][0]];
  g.ws = (gpio_num_t) PINS[KOMBI[k][1]];
  g.dout = (gpio_num_t) PINS[KOMBI[k][2]];
  g.din = I2S_GPIO_UNUSED;
}

static std::string beschreibung(int k) {
  char b[64];
  snprintf(b, sizeof(b), "Kombination %d: BCLK=GPIO%d LRCLK=GPIO%d DATA=GPIO%d", k + 1,
           PINS[KOMBI[k][0]], PINS[KOMBI[k][1]], PINS[KOMBI[k][2]]);
  return std::string(b);
}

// Schaltet auf Kombination k (0..5) und startet den Ton
static std::string setze(int k) {
  laeuft = false;
  vTaskDelay(pdMS_TO_TICKS(30));
  if (tx != nullptr) {
    i2s_channel_disable(tx);
    i2s_del_channel(tx);
    tx = nullptr;
  }
  alle_pins_ruhig();

  i2s_chan_config_t cc = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  cc.auto_clear = true;
  if (i2s_new_channel(&cc, &tx, nullptr) != ESP_OK) {
    ESP_LOGE(TAG, "i2s_new_channel fehlgeschlagen");
    tx = nullptr;
    return "Fehler: I2S-Kanal";
  }
  i2s_std_config_t sc = {};
  sc.clk_cfg = I2S_STD_CLK_DEFAULT_CONFIG(RATE);
  sc.slot_cfg = I2S_STD_PHILIPS_SLOT_DEFAULT_CONFIG(I2S_DATA_BIT_WIDTH_16BIT, I2S_SLOT_MODE_STEREO);
  gpio_config_fuer(k, sc.gpio_cfg);
  if (i2s_channel_init_std_mode(tx, &sc) != ESP_OK || i2s_channel_enable(tx) != ESP_OK) {
    ESP_LOGE(TAG, "I2S-Init fehlgeschlagen");
    i2s_del_channel(tx);
    tx = nullptr;
    return "Fehler: I2S-Init";
  }
  if (task == nullptr) xTaskCreate(ton_task, "ton_task", 4096, nullptr, 5, &task);
  laeuft = true;
  const std::string text = beschreibung(k);
  ESP_LOGI(TAG, "%s", text.c_str());
  return text;
}

// Ton aus, I2S weg, alle drei Leitungen auf LOW
static void stopp() {
  laeuft = false;
  vTaskDelay(pdMS_TO_TICKS(30));
  if (tx != nullptr) {
    i2s_channel_disable(tx);
    i2s_del_channel(tx);
    tx = nullptr;
  }
  alle_pins_ruhig();
  ESP_LOGI(TAG, "Test beendet, alle Pins LOW");
}

}  // namespace audio_pin_test
