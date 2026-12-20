// =============================================================================
//  Alarmton-Erzeuger fuer den NS4168 am Guition ESP32-S3-4848S040
//
//  V2, Schritt 1 (25.11.2026): Die Toene werden nicht mehr direkt an I2S
//  geschrieben, sondern an ESPHomes i2s_audio-Speaker uebergeben. Der Speaker
//  laeuft mit `timeout: never` und fuellt Luecken selbst mit Stille - der Takt
//  bleibt also wie in V1 dauerhaft an (V1-Problem: offene Leitungen -> NS4168
//  verstaerkt Muell). Grund fuer den Umbau: In V2 soll ueber denselben Ausgang
//  Musik (Sendspin) laufen, dafuer muss ESPHome den I2S-Ausgang besitzen.
//
//  V1-Fassung (eigener I2S-Treiber): V1/esphome/alarm_audio.h
//
//  Format: 16 bit, Stereo, 48 kHz (gleicher Inhalt links/rechts, der NS4168
//  spielt nur einen Kanal). 48 kHz, weil Sendspin/Opus spaeter 48 kHz liefert.
// =============================================================================
#pragma once

#include <cmath>
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_timer.h"
#include "esphome/core/log.h"
#include "esphome/components/audio/audio.h"
#include "esphome/components/speaker/speaker.h"

namespace alarm_audio {

static const char *const TAG = "alarm_audio";

enum Modus : int { STILLE = 0, PIEPTON = 1, KLINGEL = 2 };

static constexpr int RATE = 48000;
static constexpr int BLOCK = 480;  // 10 ms

static esphome::speaker::Speaker *spk = nullptr;
static TaskHandle_t task = nullptr;
static volatile int modus = STILLE;
static volatile float lautstaerke = 0.0f;  // 0..1, wird mit grenze multipliziert
static volatile float grenze = 0.3f;       // Obergrenze der Aussteuerung

// Toene: Piepton 1 kHz, 250 ms an / 250 ms aus.
// Klingel: E6/C6 im Wechsel alle 62,5 ms fuer 0,5 s, dann 0,5 s Pause.
//
// Erzeugung per Sinustabelle + Phasenakkumulator, nur Ganzzahlrechnung.
// (Erste V2-Fassung rechnete sinf() je Abtastwert: bei 48 kHz brauchte das so
// viel Rechenzeit wie der Ton dauert -> Speaker lief leer -> Stocken/Verzerrung.)
static constexpr int TAB_BITS = 10;
static int16_t sinus[1 << TAB_BITS];  // liegt im internen RAM
static constexpr uint32_t schritt(float f) { return (uint32_t) (f / RATE * 4294967296.0); }
static constexpr uint32_t S_PIEP = schritt(1000.0f);
static constexpr uint32_t S_HOCH = schritt(1318.5f);
static constexpr uint32_t S_TIEF = schritt(1046.5f);

// Schrittweite fuer Abtastwert t, 0 = Pause
static inline uint32_t schritt_fuer(int m, uint32_t t) {
  if (m == PIEPTON) return (t % (RATE / 2)) < (RATE / 4) ? S_PIEP : 0;
  if (m == KLINGEL) {
    const uint32_t im_takt = t % RATE;  // 1 s Zyklus
    if (im_takt >= RATE / 2) return 0;
    return ((im_takt / (RATE / 16)) % 2) == 0 ? S_HOCH : S_TIEF;
  }
  return 0;
}

static void audio_task(void *) {
  static int16_t buf[2 * BLOCK];
  uint32_t n = 0;
  uint32_t phase = 0;  // laeuft ueber Frequenzwechsel weiter -> kein Knacken
  float pegel = 0.0f;  // weich nachgefuehrt, verhindert Knacken bei Wechseln
  // Messung (Fehlersuche Stocken 25.11.): erzeugte Audiodauer gegen Echtzeit,
  // Rechenzeit fuer die Toene, Wartezeit in play()
  int64_t mess_start = 0, rechen_us = 0, warte_us = 0;
  uint32_t mess_bloecke = 0;
  while (true) {
    const float ziel = (modus == STILLE) ? 0.0f : lautstaerke * grenze;
    // Ganz still und eingeschwungen: nichts schicken, der Speaker fuellt
    // selbst mit Stille auf (spart Rechenzeit, Takt laeuft trotzdem)
    if (ziel == 0.0f && pegel < 1e-4f) {
      pegel = 0.0f;
      mess_start = 0;
      vTaskDelay(pdMS_TO_TICKS(10));
      continue;
    }
    const int64_t t0 = esp_timer_get_time();
    if (mess_start == 0) {
      mess_start = t0;
      rechen_us = warte_us = 0;
      mess_bloecke = 0;
    } else if (t0 - mess_start >= 2000000) {
      ESP_LOGD(TAG, "Messung: %u ms Audio in %lld ms erzeugt, Rechenzeit %lld ms, in play() gewartet %lld ms",
               (unsigned) (mess_bloecke * 10), (t0 - mess_start) / 1000, rechen_us / 1000, warte_us / 1000);
      mess_start = t0;
      rechen_us = warte_us = 0;
      mess_bloecke = 0;
    }
    // Pegel je Block nachfuehren (~30 ms Zeitkonstante), innerhalb des Blocks
    // linear ueberblenden; Verstaerkung als Q16-Ganzzahl
    const float pegel_neu = pegel + (ziel - pegel) * 0.28f;
    int32_t g = (int32_t) (pegel * 65536.0f);
    const int32_t dg = ((int32_t) (pegel_neu * 65536.0f) - g) / BLOCK;
    pegel = pegel_neu;
    const int m = modus;
    for (int i = 0; i < BLOCK; i++) {
      const uint32_t s = schritt_fuer(m, n + i);
      int16_t v = 0;
      if (s != 0) {
        phase += s;
        v = (int16_t) (((int32_t) sinus[phase >> (32 - TAB_BITS)] * g) >> 16);
      }
      g += dg;
      buf[2 * i] = v;
      buf[2 * i + 1] = v;
    }
    n += BLOCK;
    const int64_t t1 = esp_timer_get_time();
    const uint8_t *p = (const uint8_t *) buf;
    size_t rest = sizeof(buf);
    while (rest > 0) {
      const size_t w = spk->play(p, rest, pdMS_TO_TICKS(50));
      p += w;
      rest -= w;
    }
    rechen_us += t1 - t0;
    warte_us += esp_timer_get_time() - t1;
    mess_bloecke++;
  }
}

// Einmal beim Booten aufrufen: startet den Speaker (laeuft dann dauerhaft mit
// Stille) und den Ton-Task
static void starte(esphome::speaker::Speaker *speaker, float obergrenze) {
  if (task != nullptr) return;
  spk = speaker;
  grenze = obergrenze;
  for (int i = 0; i < (1 << TAB_BITS); i++)
    sinus[i] = (int16_t) lroundf(32767.0f * sinf(2.0f * (float) M_PI * i / (1 << TAB_BITS)));
  spk->set_audio_stream_info(esphome::audio::AudioStreamInfo(16, 2, RATE));
  spk->start();
  xTaskCreate(audio_task, "alarm_audio", 4096, nullptr, 5, &task);
  ESP_LOGI(TAG, "Alarmton ueber ESPHome-Speaker (48 kHz Stereo, Obergrenze %.0f %%)", obergrenze * 100.0f);
}

static void setze(int neuer_modus, float neue_lautstaerke) {
  lautstaerke = neue_lautstaerke < 0 ? 0 : (neue_lautstaerke > 1 ? 1 : neue_lautstaerke);
  if (modus != neuer_modus) ESP_LOGD(TAG, "Modus %d, Lautstaerke %.0f %%", neuer_modus, lautstaerke * 100.0f);
  modus = neuer_modus;
}

static void stille() { setze(STILLE, 0.0f); }
static int aktueller_modus() { return modus; }

}  // namespace alarm_audio
