// =============================================================================
//  Waage-Modus (Wasserverbrauch-Anzeige, 13.12.2026)
//
//  Waehrend des Waage-Modus ist WLAN aus und nur Bluetooth an. Die Pakete der
//  Xiaomi-Waage S400 werden hier gesammelt (je Messwert nur das erste Paket,
//  erkannt an der Paketnummer im unverschluesselten MiBeacon-Kopf) und nach
//  der Rueckkehr ins WLAN ueber den BT-Proxy an HA nachgereicht. HA
//  (Xiaomi BLE) entschluesselt sie wie live empfangene Pakete.
//
//  Ende der Messung (ohne Schluessel, nur am Kopf erkennbar):
//   - nach dem ersten Messwert 20 s lang kein neuer Messwert, oder
//   - die Waage sendet wieder "leer" (Paket ohne Messwert) und der letzte
//     Messwert ist mindestens 8 s alt.
// =============================================================================
#pragma once

#include <cstdint>
#include <cstring>
#include <esp_heap_caps.h>
#include "esphome/components/esp32_ble/ble.h"
#include "esphome/components/esp32_ble/ble_scan_result.h"
#include "esphome/components/bluetooth_proxy/bluetooth_proxy.h"

namespace waage {

static constexpr uint32_t RUHE_MS = 20000;       // Ende nach so langer Ruhe
static constexpr uint32_t LEER_MIN_MS = 8000;    // "leer" zaehlt erst danach
static constexpr int MAX_PAKETE = 24;

struct Paket {
  uint64_t adresse;
  int8_t rssi;
  uint8_t typ;
  uint8_t laenge;
  uint8_t daten[62];
};

static Paket pakete[MAX_PAKETE];
static int anzahl = 0;           // gepufferte Pakete
static int messwerte = 0;        // verschiedene Messwert-Pakete
static int letzte_nr = -1;       // Paketnummer (frame counter) des letzten Messwerts
static uint32_t letzter_messwert_ms = 0;
static uint32_t letztes_leer_ms = 0;

inline void zuruecksetzen() {
  anzahl = 0;
  messwerte = 0;
  letzte_nr = -1;
  letzter_messwert_ms = 0;
  letztes_leer_ms = 0;
}

// Ein Paket der Waage auswerten (nur waehrend des Waage-Modus aufrufen)
inline void paket(const esphome::esp32_ble::BLEScanResult &r, uint32_t jetzt) {
  const uint16_t len = (uint16_t) r.adv_data_len + r.scan_rsp_len;
  const uint8_t *b = r.ble_adv;
  // Dienstdaten 0xFE95 (Xiaomi MiBeacon) suchen
  for (uint16_t i = 0; i + 1 < len;) {
    const uint8_t l = b[i];
    if (l == 0 || i + 1 + l > len) break;
    if (b[i + 1] == 0x16 && l >= 3 + 5 && b[i + 2] == 0x95 && b[i + 3] == 0xFE) {
      const uint8_t *sd = b + i + 4;
      const uint16_t frctrl = sd[0] | (sd[1] << 8);
      const int nr = sd[4];
      const bool mit_messwert = (frctrl >> 6) & 1;
      if (!mit_messwert) {
        letztes_leer_ms = jetzt;
        return;
      }
      if (nr == letzte_nr) return;  // Wiederholung desselben Messwerts
      letzte_nr = nr;
      messwerte++;
      letzter_messwert_ms = jetzt;
      if (anzahl < MAX_PAKETE) {
        Paket &p = pakete[anzahl++];
        p.adresse = esphome::esp32_ble::ble_addr_to_uint64(r.bda);
        p.rssi = r.rssi;
        p.typ = r.ble_addr_type;
        p.laenge = len > sizeof(p.daten) ? sizeof(p.daten) : (uint8_t) len;
        memcpy(p.daten, b, p.laenge);
      }
      ESP_LOGI("waage", "Messwert-Paket Nr. %d gepuffert (%d), RSSI %d dBm", nr, anzahl, r.rssi);
      return;
    }
    i += 1 + l;
  }
}

inline bool fertig(uint32_t jetzt) {
  if (messwerte == 0) return false;
  const uint32_t seit = jetzt - letzter_messwert_ms;
  if (seit > RUHE_MS) return true;
  return letztes_leer_ms != 0 && (int32_t) (letztes_leer_ms - letzter_messwert_ms) > 0 && seit > LEER_MIN_MS;
}

// HA hat den Proxy wieder abonniert?
inline bool proxy_bereit() {
  auto *proxy = esphome::bluetooth_proxy::global_bluetooth_proxy;
  return proxy != nullptr && proxy->get_api_connection() != nullptr;
}

// Gepufferte Pakete ueber den BT-Proxy an HA nachreichen
inline void nachreichen() {
  if (anzahl == 0) return;
  auto *proxy = esphome::bluetooth_proxy::global_bluetooth_proxy;
  auto *conn = proxy != nullptr ? proxy->get_api_connection() : nullptr;
  if (conn == nullptr) {
    ESP_LOGW("waage", "HA hat den BT-Proxy nicht abonniert - %d Pakete verworfen", anzahl);
    anzahl = 0;
    return;
  }
  static esphome::api::BluetoothLERawAdvertisementsResponse antwort;
  int gesendet = 0;
  antwort.advertisements_len = 0;
  for (int i = 0; i < anzahl; i++) {
    auto &a = antwort.advertisements[antwort.advertisements_len++];
    a.address = pakete[i].adresse;
    a.rssi = pakete[i].rssi;
    a.address_type = pakete[i].typ;
    a.data_len = pakete[i].laenge;
    memcpy(a.data, pakete[i].daten, pakete[i].laenge);
    if (antwort.advertisements_len >= antwort.advertisements.size() || i == anzahl - 1) {
      if (conn->send_message(antwort)) gesendet += antwort.advertisements_len;
      antwort.advertisements_len = 0;
    }
  }
  ESP_LOGI("waage", "%d von %d Paketen an HA nachgereicht", gesendet, anzahl);
  anzahl = 0;
}

}  // namespace waage
