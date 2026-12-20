// =============================================================================
//  Musikauswahl (Wasserverbrauch Bad EG, V2 Stufe 3)
//
//  Baut aus "Name|URI"-Zeilen (Attribute radio/listen von
//  sensor.wasserverbrauch_bad_eg_musikauswahl) eine LVGL-Liste aus Knoepfen.
//  Ein Tipp ruft `abspielen(uri)` auf - die Funktion setzt die YAML beim Boot.
// =============================================================================
#pragma once

#include <functional>
#include <string>
#include <vector>
#include "lvgl.h"

namespace auswahl {

static std::function<void(const std::string &)> abspielen;
static std::vector<std::string> uris;  // Index = user_data des Knopfes

static void geklickt(lv_event_t *e) {
  const size_t i = (size_t) (uintptr_t) lv_event_get_user_data(e);
  if (i < uris.size() && abspielen) abspielen(uris[i]);
}

// Fuellt `liste` neu. Schrift und Farben erben die Knoepfe von der Liste.
// `symbol` (UTF-8, z. B. MDI-Radio) steht vor jedem Eintrag, wenn gesetzt;
// `symbol_schrift` ist die LVGL-Schrift, die diese Glyphe enthaelt.
static void fuelle(lv_obj_t *liste, const std::string &zeilen, const char *symbol = nullptr,
                   const lv_font_t *symbol_schrift = nullptr) {
  lv_obj_clean(liste);
  // Kein Flex-Layout (ist in der Firmware nicht eingebaut): Knoepfe von Hand
  // untereinander setzen, 56 px hoch + 8 px Abstand; die Liste scrollt.
  uris.clear();
  size_t start = 0;
  while (start < zeilen.size()) {
    size_t ende = zeilen.find('\n', start);
    if (ende == std::string::npos) ende = zeilen.size();
    const std::string zeile = zeilen.substr(start, ende - start);
    start = ende + 1;
    const size_t trenner = zeile.rfind('|');
    if (trenner == std::string::npos) continue;
    const std::string name = zeile.substr(0, trenner);
    uris.push_back(zeile.substr(trenner + 1));

    lv_obj_t *knopf = lv_button_create(liste);
    lv_obj_set_width(knopf, lv_pct(100));
    lv_obj_set_height(knopf, 56);
    lv_obj_set_pos(knopf, 0, (int32_t) (uris.size() - 1) * 64);
    lv_obj_set_style_bg_color(knopf, lv_color_hex(0x1F1F1F), LV_PART_MAIN);
    lv_obj_set_style_bg_color(knopf, lv_color_hex(0x38BDF8), (lv_style_selector_t) (LV_PART_MAIN | LV_STATE_PRESSED));
    lv_obj_set_style_radius(knopf, 10, LV_PART_MAIN);
    lv_obj_set_style_shadow_width(knopf, 0, LV_PART_MAIN);
    lv_obj_add_event_cb(knopf, geklickt, LV_EVENT_CLICKED, (void *) (uintptr_t) (uris.size() - 1));

    int32_t text_x = 8;
    if (symbol != nullptr && symbol_schrift != nullptr) {
      lv_obj_t *sym = lv_label_create(knopf);
      lv_label_set_text(sym, symbol);
      lv_obj_set_style_text_font(sym, symbol_schrift, LV_PART_MAIN);
      lv_obj_set_style_text_color(sym, lv_color_hex(0x38BDF8), LV_PART_MAIN);
      lv_obj_align(sym, LV_ALIGN_LEFT_MID, 4, 0);
      text_x = 56;
    }
    lv_obj_t *text = lv_label_create(knopf);
    lv_label_set_text(text, name.c_str());
    lv_label_set_long_mode(text, LV_LABEL_LONG_DOT);
    lv_obj_set_width(text, 400 - text_x);
    lv_obj_align(text, LV_ALIGN_LEFT_MID, text_x, 0);
  }
  if (uris.empty()) {
    lv_obj_t *text = lv_label_create(liste);
    lv_label_set_text(text, "Keine Einträge");
  }
}

}  // namespace auswahl
