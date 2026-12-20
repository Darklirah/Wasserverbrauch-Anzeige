// =============================================================================
//  Eigener Audiotreiber fuer den NS4168 am Guition ESP32-S3-4848S040
//
//  Ersetzt ESPHomes i2s_audio/speaker/rtttl. Grund (Test 25.11.2026): ESPHome
//  schaltet den I2S-Ausgang nach jedem Ton ab, dann haengen GPIO1/2/40 offen und
//  der NS4168 (keine eigene Lautstaerkeregelung, 2,5 W) verstaerkt Muell und
//  Gleichanteil -> Rauschen, Plopp, warme Lautsprecherkabel. Dieser Treiber
//  laesst den Takt immer laufen und schickt in Pausen echte Stille.
//
//  Pins (per Pin-Rotationstest bestaetigt): BCLK=GPIO1, LRCLK=GPIO2, DATA=GPIO40
//  Format: Philips-I2S, 16 kHz, 16 bit, Stereo (gleicher Inhalt links/rechts,
//  der NS4168 spielt nur einen Kanal).
// =============================================================================
#pragma once

#include <cmath>
#include <cstring>
#include "driver/i2s_std.h"
#include "driver/gpio.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esphome/core/log.h"

namespace alarm_audio {

static const char *const TAG = "alarm_audio";

enum Modus : int { STILLE = 0, PIEPTON = 1, KLINGEL = 2 };

static constexpr int PIN_BCLK = 1;
static constexpr int PIN_LRCLK = 2;
static constexpr int PIN_DATA = 40;
static constexpr int RATE = 16000;
static constexpr int BLOCK = 160;  // 10 ms

static i2s_chan_handle_t tx = nullptr;
static TaskHandle_t task = nullptr;
static volatile int modus = STILLE;
static volatile float lautstaerke = 0.0f;  // 0..1, wird mit grenze multipliziert
static volatile float grenze = 0.3f;       // Obergrenze der Aussteuerung

// Toene: Piepton 1 kHz, 250 ms an / 250 ms aus.
// Klingel: E6/C6 im Wechsel alle 62,5 ms fuer 0,5 s, dann 0,5 s Pause.
static float probe(uint32_t t) {
  const float zeit = (float) t / RATE;
  switch (modus) {
    case PIEPTON: {
      const bool an = (t % (RATE / 2)) < (RATE / 4);
      return an ? sinf(2.0f * (float) M_PI * 1000.0f * zeit) : 0.0f;
    }
    case KLINGEL: {
      const uint32_t im_takt = t % RATE;  // 1 s Zyklus
      if (im_takt >= RATE / 2) return 0.0f;
      const bool hoch = ((im_takt / (RATE / 16)) % 2) == 0;
      const float f = hoch ? 1318.5f : 1046.5f;
      return sinf(2.0f * (float) M_PI * f * zeit);
    }
    default:
      return 0.0f;
  }
}

static void audio_task(void *) {
  static int16_t buf[2 * BLOCK];
  uint32_t n = 0;
  float pegel = 0.0f;  // weich nachgefuehrt, verhindert Knacken bei Wechseln
  while (true) {
    const float ziel = (modus == STILLE) ? 0.0f : lautstaerke * grenze;
    for (int i = 0; i < BLOCK; i++) {
      pegel += (ziel - pegel) * 0.002f;
      const int16_t v = (int16_t) (probe(n + i) * pegel * 32767.0f);
      buf[2 * i] = v;
      buf[2 * i + 1] = v;
    }
    n += BLOCK;
    size_t geschrieben = 0;
    i2s_channel_write(tx, buf, sizeof(buf), &geschrieben, portMAX_DELAY);
  }
}

// Einmal beim Booten aufrufen: Takt laeuft ab jetzt dauerhaft mit Stille
static void starte(float obergrenze) {
  if (tx != nullptr) return;
  grenze = obergrenze;
  i2s_chan_config_t cc = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  cc.auto_clear = true;
  if (i2s_new_channel(&cc, &tx, nullptr) != ESP_OK) {
    ESP_LOGE(TAG, "i2s_new_channel fehlgeschlagen");
    tx = nullptr;
    return;
  }
  i2s_std_config_t sc = {};
  sc.clk_cfg = I2S_STD_CLK_DEFAULT_CONFIG(RATE);
  sc.slot_cfg = I2S_STD_PHILIPS_SLOT_DEFAULT_CONFIG(I2S_DATA_BIT_WIDTH_16BIT, I2S_SLOT_MODE_STEREO);
  sc.gpio_cfg.mclk = I2S_GPIO_UNUSED;
  sc.gpio_cfg.bclk = (gpio_num_t) PIN_BCLK;
  sc.gpio_cfg.ws = (gpio_num_t) PIN_LRCLK;
  sc.gpio_cfg.dout = (gpio_num_t) PIN_DATA;
  sc.gpio_cfg.din = I2S_GPIO_UNUSED;
  if (i2s_channel_init_std_mode(tx, &sc) != ESP_OK || i2s_channel_enable(tx) != ESP_OK) {
    ESP_LOGE(TAG, "I2S-Init fehlgeschlagen");
    i2s_del_channel(tx);
    tx = nullptr;
    return;
  }
  xTaskCreate(audio_task, "alarm_audio", 4096, nullptr, 5, &task);
  ESP_LOGI(TAG, "Audio laeuft (BCLK=%d LRCLK=%d DATA=%d, Obergrenze %.0f %%)", PIN_BCLK, PIN_LRCLK,
           PIN_DATA, obergrenze * 100.0f);
}

static void setze(int neuer_modus, float neue_lautstaerke) {
  lautstaerke = neue_lautstaerke < 0 ? 0 : (neue_lautstaerke > 1 ? 1 : neue_lautstaerke);
  if (modus != neuer_modus) ESP_LOGD(TAG, "Modus %d, Lautstaerke %.0f %%", neuer_modus, lautstaerke * 100.0f);
  modus = neuer_modus;
}

static void stille() { setze(STILLE, 0.0f); }
static int aktueller_modus() { return modus; }

}  // namespace alarm_audio
