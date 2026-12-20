// =============================================================================
//  Wetter-Helfer fuer die Ruheseite (Wasserverbrauch Bad EG, V2 Stufe 2)
//
//  HA-Wetterzustand (weather.*) -> MDI-Symbol (UTF-8) und deutscher Text.
//  Vorhersage-Tage kommen aus sensor.wasserverbrauch_bad_eg_wetter_vorhersage
//  als "Wochentag|Zustand|Max|Min|Regen mm", z. B. "Do|cloudy|4|-2|0.0".
// =============================================================================
#pragma once

#include <string>
#include <vector>

namespace wetter {

struct Zustand {
  const char *ha;
  const char *symbol;  // MDI-Glyphe als UTF-8
  const char *text;
};

// MDI: weather-* liegt bei U+F0590..F059E, dazu F067E/F067F/F0F31
static const Zustand ZUSTAENDE[] = {
    {"sunny", "\U000F0599", "Sonnig"},
    {"clear-night", "\U000F0594", "Klar"},
    {"partlycloudy", "\U000F0595", "Teilweise bewölkt"},
    {"cloudy", "\U000F0590", "Bewölkt"},
    {"fog", "\U000F0591", "Nebel"},
    {"hail", "\U000F0592", "Hagel"},
    {"lightning", "\U000F0593", "Gewitter"},
    {"lightning-rainy", "\U000F067E", "Gewitter, Regen"},
    {"pouring", "\U000F0596", "Starkregen"},
    {"rainy", "\U000F0597", "Regen"},
    {"snowy", "\U000F0598", "Schnee"},
    {"snowy-rainy", "\U000F067F", "Schneeregen"},
    {"windy", "\U000F059D", "Windig"},
    {"windy-variant", "\U000F059E", "Windig"},
    {"exceptional", "\U000F0026", "Unwetter"},
};

static const Zustand *finde(const std::string &ha) {
  for (const auto &z : ZUSTAENDE)
    if (ha == z.ha) return &z;
  return nullptr;
}

static std::string symbol(const std::string &ha) {
  const Zustand *z = finde(ha);
  return z ? z->symbol : "";
}

static std::string text(const std::string &ha) {
  const Zustand *z = finde(ha);
  return z ? z->text : ha;
}

struct Tag {
  std::string wochentag, zustand, max, min, regen;
  bool gueltig = false;
};

static Tag zerlege(const std::string &s) {
  Tag t;
  std::vector<std::string> teile;
  size_t start = 0;
  while (true) {
    size_t p = s.find('|', start);
    teile.push_back(s.substr(start, p == std::string::npos ? std::string::npos : p - start));
    if (p == std::string::npos) break;
    start = p + 1;
  }
  if (teile.size() < 5) return t;
  t.wochentag = teile[0];
  t.zustand = teile[1];
  t.max = teile[2];
  t.min = teile[3];
  t.regen = teile[4];
  t.gueltig = true;
  return t;
}

// "4° / -2°"
static std::string max_min(const Tag &t) { return t.max + "° / " + t.min + "°"; }

}  // namespace wetter
