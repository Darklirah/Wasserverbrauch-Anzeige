# Water Usage Display

[Deutsche Version](Projektbeschreibung.md)

A tabletop device for the bathroom: it shows water usage live, warns you when it gets too much, and doubles as a clock, weather station and music player.

## Key to symbols

| Symbol | Meaning |
|---|---|
| ![Warning sign: dangerous voltage](bilder/warnung_spannung.svg) | **Danger:** dangerous voltage, risk of fatal electric shock. Warning sign W012 “Warning; Electricity” according to ISO 7010 |
| ![General warning sign](bilder/warnung_allgemein.svg) | **Caution:** the device or its components can be damaged. W001 “General warning sign” according to ISO 7010 |
| ![Stop sign](bilder/zeichen_stopp.svg) | **Note:** important information, be sure to read and follow it |

## 1. What is it for?

The water usage display sits in the bathroom and shows **live, while you shower or run a tap, how much water has already flowed**. If a configurable amount is exceeded, or the water runs for too long, the device sounds a ringtone that gradually gets louder.

It helps with three things:

- **Saving water:** you see the litres while you shower, not just on the yearly bill.
- **Noticing forgotten taps:** if water runs longer than the configured time, the alarm sounds even for a small amount.
- **Being useful in between:** when no water is flowing, the device is a clock, weather display, room thermometer and music player.

![The finished device showing the idle page](bilder/foto_vorn.jpg)
*The finished device showing the idle page*

![Back with speaker grille and USB-C connection](bilder/foto_hinten.jpg)
*Back with speaker grille and USB-C connection*

The usage values come from Home Assistant. They are based on the flow rate reported by the water softener (Grünbeck softliQ). The display, the alarm and the controls run on the device itself.

> ![Stop sign](bilder/zeichen_stopp.svg)
>
> **What it is not**  
> The device displays and warns; it does not shut off any water. Without a connection to Home Assistant it receives no new usage values. It is not intended as protection against water damage.

> **What it is**  
> A usage display that helps you reduce your water consumption, plus a bathroom clock and bathroom music player.

> **The device speaks German**  
> The texts on the screen and the entity names in Home Assistant are German. This guide gives the German name first and the meaning in brackets.


## 2. What can it do?


### Four pages that switch by themselves

The device decides which page is shown: **water comes before music, music comes before the idle page.**

![Water page: 19 litres drawn, flow rate 13.8 L/min](bilder/anzeige_wasser.jpg)
*Water page: 19 litres drawn, flow rate 13.8 L/min*

![Alarm: the number flashes yellow and red. The alarm limit is set lower than the default here](bilder/anzeige_alarm.jpg)
*Alarm: the number flashes yellow and red. The alarm limit is set lower than the default here*

![Music page with album cover; long titles scroll](bilder/anzeige_musik.jpg)
*Music page with album cover; long titles scroll*

![Music page with a radio station](bilder/anzeige_radio.jpg)
*Music page with a radio station*

![Music selection, Radio tab](bilder/anzeige_auswahl_radio.jpg)
*Music selection, Radio tab*

![Music selection, Listen (playlists) tab](bilder/anzeige_auswahl_listen.jpg)
*Music selection, Listen (playlists) tab*

| Page | When | Content |
|---|---|---|
| Water | Water is running, alarm or test run; stays for another 30 s afterwards | Litres drawn as a large number and outer ring, flow rate in L/min as inner ring |
| Music | Music Assistant is playing or paused | Cover, title, artist, volume, mute, previous, play/pause, stop, next |
| Music selection | Tap the idle page | Radio stations, playlists, shuffle; closes after 30 s without a touch |
| Idle | otherwise | Time, date, weather with 3-day forecast, indoor temperature and humidity |

The Wi-Fi symbol at the top right shows the connection to Home Assistant: green means connected, red means disconnected.


### Water display

- The outer ring is divided into three equal sections: **0–12 L, 12–30 L and 30–200 L**. This keeps small amounts easy to read.
- The colour blends **from green through yellow to red**: green up to 9 L, yellow around 20 L, red from 35 L.
- The inner blue ring shows the flow rate from 0 to 20 L/min.


### Alarm

- **Volume alarm:** from “Ton ab” (sound from, 50 L) it rings quietly and gets louder until “Volle Lautstärke ab” (full volume from, 60 L).
- **Continuous flow alarm:** if water runs for longer than 10 minutes, it rings as well. The volume then rises over one minute.
- The litre number flashes yellow and red; the louder the alarm, the faster it flashes.
- **Acknowledging:** tap anywhere on the screen. It then stays silent until the next time water is drawn. Without a tap, the volume alarm ends when the water stops.
- Every acknowledgement is sent to Home Assistant as the event `esphome.wasser_quittung` with amount, reason and time. Up to 20 are stored, even across a restart, and sent as soon as the connection is up.


### Ringtone

- Selectable in Home Assistant: the built-in standard bell or your own **MP3 or WAV file**.
- Your own sounds are stored in `/config/www/wecker` and can be uploaded in Home Assistant via **Media → My media → wecker → Manage**.
- At most **500 KB**; longer files are cut off.
- An incomplete download is discarded and retried up to five times.

> **Save ringtones at 48 kHz**  
> Audio output runs at 48 kHz. The device converts other sample rates. Files at 48 kHz avoid the conversion and possible problems.


### Music

- The device is a speaker for **Music Assistant**. Music can be started on the device or in Home Assistant.
- When water starts running, **the music pauses**. It resumes once the water stops.
- “Zurück” (back) in the music selection shows the idle page while the music keeps playing. Tapping the idle page returns to the music page.
- A loading indicator spins until a track plays.


### Indoor climate and brightness

- An SHT31 sensor in the left side wall measures **temperature and humidity**. The values appear on the idle page and in Home Assistant.
- The idle page dims after 60 s without a touch. Touching it, water or music makes it bright again.


### Settings in Home Assistant

All values can be changed on the device page and survive a restart. The table lists the defaults.

| Setting | Default | Range | Effect |
|---|---|---|---|
| Ton ab (sound from) | 50 L | 1–200 L | Amount at which the alarm starts |
| Volle Lautstärke ab (full volume from) | 60 L | 1–200 L | End of the volume ramp |
| Dauerfluss-Alarm nach (continuous flow alarm after) | 10 min | 1–120 min | Longest time water may run |
| Lautstärke Beginn / maximal (start / maximum volume) | 10 % / 80 % | 0–100 % | Start and end of the ramp |
| Lautstärke-Obergrenze (volume limit) | 30 % | 5–100 % | Limit for bell and beep |
| Wasseranzeige Nachlauf (water page hold) | 30 s | 0–600 s | How long the water page stays after the water stops |
| Helligkeit / gedimmt (brightness / dimmed) | 100 % / 10 % | 5–100 % / 1–100 % | Screen brightness |
| Dimmen nach (dim after) | 60 s | 0–3600 s | 0 = never dim |
| Abfrageintervall Innensensor (indoor sensor interval) | 30 s | 2–300 s | 5–10 s is a good value if it should react faster |

There are three switches for testing: **Testlauf** (test run) simulates drawing up to 80 L with ring, colours and alarm. **Piepton-Test** (beep test) plays a quiet tone for 20 s. **Testmodus** (test mode) hides real water usage and must be switched off again after testing.


## 3. Construction and dimensions

![Dimensional drawing, all values in mm](bilder/masszeichnung_en.svg)
*Dimensional drawing, all values in mm*

![Section through the centre, front on the left](bilder/schnitt_gesamt.png)
*Section through the centre, front on the left*

1. Display, pressed flush into the front
2. Space behind the display for plugs and wires
3. Sealed speaker chamber with a bass reflex port through the base
4. 40 mm speaker
5. TPU gasket
6. Cover, holds the speaker in place
7. Speaker grille
8. TPU foot

![Left side: four slots in front of the sensor](bilder/cad_links.png)
*Left side: four slots in front of the sensor*

![The same side on the finished device](bilder/foto_links.jpg)
*The same side on the finished device*


### Electronics

| Part | Details |
|---|---|
| Display | Guition ESP32-S3-4848S040, 4 inch, 480 × 480, touch, powered via USB-C |
| Power supply | USB-C, 5 V, **at least 2 A, preferably 3 A**, e.g. the [Raspberry Pi 15W USB-C Power Supply (5.1 V, 3 A)](https://www.raspberrypi.com/products/type-c-power-supply/) |
| Speaker | Ø 40 mm, 20 mm deep, 8 Ω, 3 W: [model used, on Amazon Germany (B0DW5CZZM8)](https://www.amazon.de/dp/B0DW5CZZM8) |
| Sensor | SHT31 board, 10.5 × 13 mm, I²C address 0x44 |
| Wiring | 4 thin wires with a 4-pin plug for the sensor, 2-core speaker cable approx. 1 × 2 mm with a 2-pin plug, both plugs with 1 mm pitch |

The display has to be modified before assembly, see the next chapter.


## 4. Modifying the display

The display is sold as a switch module with relay connections. Sound, the sensor and the slim case require four changes: the audio output is re-soldered, the large connector is removed, the serial port is used as a second I²C bus, and its supply is converted from 5 V to 3.3 V.

> [!CAUTION]
> ![Warning sign: dangerous voltage](bilder/warnung_spannung.svg) ![Stop sign](bilder/zeichen_stopp.svg)
>
> **Disconnect the power first**  
> Unplug USB. Wall versions with relays have a mains voltage base (230 V): separate the display from it before any work and **never plug it back on**. Afterwards the display is powered via USB-C only.

![Back of the display board, simplified sketch. Red: removed, green: used](bilder/umbau_platine.svg)
*Back of the display board, simplified sketch. Red: removed, green: used*

1. Speaker connector P7, labelled “speak”
2. Solder bridges for the audio output, enlarged on the right
3. Large connector H1: removed
4. Serial port P1: the sensor is connected here
5. Q1 (SOT23), short-circuit protection for the 5 V on P1: removed
6. S3, carries 3.3 V: starting point of the wire bridge (green line)


### Enabling the audio output

As delivered, GPIO1, GPIO2 and GPIO40 lead to the relays. The NS4168 amplifier is already on the board but not connected.

- **Desolder** the three 0 Ω bridges **R25, R26 and R27** and solder them to the neighbouring positions **R21, R22 and R23**.
- Check with a multimeter: R21–R23 have continuity, R25–R27 are open, and there is no short between neighbouring positions.
- Plug the speaker into P7: 2-pin plug, **1 mm pitch**. **Do not connect either wire to GND**, because the amplifier has a bridged output.
- The relays can no longer be used afterwards.

![Modified audio output: R21–R23 are fitted, R25–R27 are empty. Speaker connector P7 on the left, next to it the NS4168 amplifier](bilder/foto_umbau_ton.jpg)
*Modified audio output: R21–R23 are fitted, R25–R27 are empty. Speaker connector P7 on the left, next to it the NS4168 amplifier*


### Removing the large connector

The 8-pin socket header **H1** (2 × 4 contacts) sticks out at the back and does not fit into the space behind the display, which is only 5 mm deep. It is therefore desoldered. Then check the pads for shorts, because 5 V and GND are close to the GPIOs there.

Nothing is lost: GPIO1, GPIO2 and GPIO40 are now needed by the amplifier. RX, TX and GND are also available on the small connector P1.

![The large connector H1 before removal](bilder/foto_umbau_h1.jpg)
*The large connector H1 before removal*


### Serial port as a second I²C bus

The first I²C bus belongs to the touchscreen. The serial port P1 is repurposed for the SHT31: **TX becomes SDA, RX becomes SCL**. Switching the signals is purely a firmware setting. Only the supply has to be modified, see below.

- The sensor plug has 4 pins with **1 mm pitch**.
- The serial log is switched off because it uses the same pins. The log is available over Wi-Fi instead.
- For flashing via USB it is best to unplug the sensor, because USB also uses RX and TX. It does not interfere with updates over Wi-Fi.

![Connector P1 after the modification, seen from the back of the display board. GND is towards the RST button. The pin labelled “+5V” now carries 3.3 V](bilder/stecker_p1.svg)
*Connector P1 after the modification, seen from the back of the display board. GND is towards the RST button. The pin labelled “+5V” now carries 3.3 V*


### Converting the supply on P1 from 5 V to 3.3 V

As delivered, P1 supplies **5 V** through Q1, a small component in a SOT23 package that protects the output against short circuits. The sensor is meant to run on 3.3 V, so **Q1 must be removed** and the pin gets a new supply.

1. **Desolder Q1 completely.** If it stays in place, 5 V and 3.3 V meet and the board can be destroyed.
2. Check with a multimeter: the “+5V” pin of P1 no longer has a connection to the 5 V supply, and the three solder pads of Q1 are not connected to each other.
3. Solder in an insulated **wire bridge from solder point S3 (3.3 V) to the single solder pad of Q1**. The trace from this pad leads to the “+5V” pin of P1. The other two pads of Q1 stay empty. First measure that S3 actually carries 3.3 V.
4. Before plugging in the sensor, measure again: there must be **3.3 V** between the “+5V” pin and GND.

![Circled in red: Q1, must be removed. Green: the wire bridge to be soldered in, from S3 to the solder pad of Q1. The red cable is left over from earlier attempts and is not part of this](bilder/foto_umbau_bruecke.jpg)
*Circled in red: Q1, must be removed. Green: the wire bridge to be soldered in, from S3 to the solder pad of Q1. The red cable is left over from earlier attempts and is not part of this*

![Q1 while being desoldered: one lead is already detached. The component must be removed completely](bilder/foto_umbau_q1.jpg)
*Q1 while being desoldered: one lead is already detached. The component must be removed completely*

![Connector P1 with its labels, Q1 to the left before removal. The wire bridge is not fitted yet](bilder/foto_umbau_p1.jpg)
*Connector P1 with its labels, Q1 to the left before removal. The wire bridge is not fitted yet*

> [!CAUTION]
> ![General warning sign](bilder/warnung_allgemein.svg)
>
> **Caution: the 3.3 V supply is not protected towards the outside**  
> Removing Q1 also removes the short-circuit protection. A short at the connector or in the sensor cable directly hits the 3.3 V supply of the board and can destroy the display. Plug and unplug the sensor **only with the power off**, check the pin assignment and for shorts beforehand, and do not connect anything else to P1. The “+5V” label on the board is no longer correct.


### GPIOs used

| Function | Signal | GPIO |
|---|---|---|
| Sound (I²S to the NS4168) | BCLK | GPIO1 |
|  | LRCLK | GPIO2 |
|  | DATA | GPIO40 |
| Sensor, second I²C bus (P1), 50 kHz | SDA | GPIO43 (TX) |
|  | SCL | GPIO44 (RX) |
| Touchscreen, first I²C bus (unchanged) | SDA | GPIO19 |
|  | SCL | GPIO45 |


## 5. 3D printing notes

All parts are provided as STEP files, **already in print orientation**, in the folder `CAD/Guition480_Gehaeuse/Druckteile`. Two files are enough for the whole set:

| File | Content | Material |
|---|---|---|
| `Druck_PETG_Gehaeuse_und_Cover.step` | Stand and cover, 194 × 108 mm, 79 mm high | PETG |
| `Druck_TPU_Teile.step` | Gasket, cable plug, sensor latch, four feet | TPU 85A–95A |


### Stand: supports in two places only

The stand lies with its **back on the print bed**, the display side facing up at an angle. This way almost all walls are steep enough. Only the ledge in the speaker ring and the grip notch need supports.

![Print orientation: back on the bed](bilder/drucklage_st.png)
*Print orientation: back on the bed*

![View from below onto the bed side, supports in green](bilder/stuetzen_unten.png)
*View from below onto the bed side, supports in green*

1. **Speaker ring: support required**
2. **Grip notch on the lower edge: support required** (14 × 8 mm, 1.5 mm high)
3. All seven holes for the snap-fit tabs: **no** supports


### The support at the speaker ring

In the speaker pocket the wall steps inwards 4.2 mm above the print bed. The TPU gasket later rests on this ledge, so it must be **flat and smooth**. Without support the first layer sags, the gasket does not seat properly, and the cover may stick out.

![Section through the speaker ring in print orientation, print bed at the bottom](bilder/stuetzen_detail.png)
*Section through the speaker ring in print orientation, print bed at the bottom*

1. Support ring (green): inner Ø 36.6 mm, outer Ø approx. 40 mm, 4.2 mm high, straight from the print bed
2. The supported ledge. On the outside it ends in a 45° slope that supports itself
3. Recess for the solder terminals: there is no ledge here, so the support ring stays open
4. Hole for a snap-fit tab: print without support

- **Place supports by hand in the slicer**, for example with the support painting tool. Automatic supports would also fill the tab holes and parts of the chamber.
- Choose the **on build plate only** setting.
- Mark only the ring-shaped underside of the ledge and the ceiling of the grip notch.
- After printing, remove the support ring from the back and clear all residue from the ledge.
- **Check before assembly:** insert the gasket. It must lie flat all the way round and must not rock.


### Print settings

| Part | Orientation | Recommendation |
|---|---|---|
| Stand | Back on the bed | 0.2 mm layers, at least 4 walls for an airtight chamber, 25 % gyroid, supports as above |
| Cover | Visible side on the bed, tabs facing up | 0.2 mm layers, 4 walls, 40 % gyroid, no supports |
| Speaker gasket | Flat ring on the bed, collar facing up | TPU, no supports |
| Cable plug | Flange on the bed | TPU, 2 walls and 10–15 % infill so it stays soft; recut the 0.3 mm slit if needed |
| Sensor latch | Crossbar on the bed, teeth facing up | TPU, print slowly, ideally two or three pieces |
| Feet (4 pieces) | Adhesive side on the bed, chamfer on top | TPU, no supports |

An elephant foot compensation of 0.2 mm helps against a squashed first layer. It also keeps the tab holes clear.

![Cover with seven snap-fit tabs](bilder/teil_Cover.png)
*Cover with seven snap-fit tabs*

![Gasket, with the notch for the cable at the top](bilder/teil_Dichtung.png)
*Gasket, with the notch for the cable at the top*

![Cable plug with slit](bilder/teil_Kabelstopfen.png)
*Cable plug with slit*

![Sensor latch with three teeth](bilder/teil_Sensorriegel.png)
*Sensor latch with three teeth*


### The tabs on the cover can break off

The cover is printed with its snap-fit tabs facing up. The print layers therefore run **across the tabs**, which makes them weak at exactly that point. Tabs have broken off on reprints. There are two ways around this:

- **Glue the cover on:** a few dots of superglue along the edge are enough. This is how it was done on the device shown. You only need to get behind the cover again if the speaker fails.
- **Change the model:** make the tabs thicker in the CAD model and reprint the cover.

> **Before gluing**  
> Test the sound first, then glue. Use the glue sparingly so that none of it runs onto the speaker cone.


## 6. Preparing the sensor: solder the wires from the back

> [!CAUTION]
> **Read before assembly**  
> The four wires must come from the **back** of the board, that is, the side with the capacitors and resistors. The sensor chip sits on the **front**. Only then does the sensor latch fit.

Inside the case the sensor chip faces outwards towards the slots. The back of the board faces the interior. Wires coming from there run straight into the case. Wires coming from the front have to go around the edge of the board, exactly where the latch sits.

![Correct: wires on the back, the red latch sits freely in front of the edge](bilder/platine_richtig.png)
*Correct: wires on the back, the red latch sits freely in front of the edge*

![The same board from the front: only the solder joints are visible here](bilder/platine_richtig2.png)
*The same board from the front: only the solder joints are visible here*

- Insert the wires through the holes from the back and solder them.
- Trim protruding wire ends on the **front**. There is only about 1.3 mm of space there.
- Keep flux and cleaning agents away from the sensor's measuring opening while soldering.


### Pin assignment

| Board | Wire colour in the photo | Display board, connector P1 |
|---|---|---|
| `SDA` | green | TX (GPIO43) |
| `SCL` | yellow | RX (GPIO44) |
| `GND` | black | GND |
| `VIN` | red | Labelled “+5V”, 3.3 V after the modification |

On the board, SDA is labelled “SAA/RH”. What counts is the assignment, not the wire colour: check your own connector before switching on for the first time.

![Back with capacitors and resistors: the wires should come from here](bilder/foto_platine_rueck.jpg)
*Back with capacitors and resistors: the wires should come from here*

![Front with labels and sensor chip](bilder/foto_platine_chip.jpg)
*Front with labels and sensor chip*

![From the side: front with the chip on the right, back on the left](bilder/foto_platine_seite.jpg)
*From the side: front with the chip on the right, back on the left*

> **The photos show assembly without the latch**  
> On the photographed device all wires are soldered to the **front**, because the sensor latch is not used there. The display and the wires hold the sensor in position. If you want to use the latch, solder the wires from the back as shown in the CAD images above.


## 7. Assembly

![All parts in the direction of assembly](bilder/explosion.png)
*All parts in the direction of assembly*

1. Cover
2. Speaker
3. TPU gasket for the speaker
4. Stand
5. SHT31 sensor board
6. Sensor latch
7. Cable plug
8. Display
9. Four feet

**Have these ready:** supports removed, display modified (audio output, connector H1 and Q1 removed, 3.3 V on P1), firmware flashed, sensor wires soldered from the back. It is best to connect everything loosely once before assembly and check it with **Piepton-Test** (beep test) and the “Innen … °C” (indoor) reading.


### Step 1: Feed the speaker cable through

Pass the cable through the small opening in the wall behind the display and pull it out through the speaker opening at the back. Leave the plug on the display side.


### Step 2: Solder the speaker

Solder the cable to the speaker. The terminals will later point **down** into the recess.


### Step 3: Insert gasket and speaker

Press the speaker into the TPU gasket. The cable runs through the notch in the gasket. Place both together in the pocket, terminals facing down.


### Step 4: Snap on the cover

Position the cover and press it on at all seven tabs until it lies **flat all the way round**. If it sticks out, first check for support residue on the speaker ring and whether the gasket is seated. To remove it, pull at the grip notch at the bottom. If tabs have broken off, glue the cover on at a few points with superglue, see 3D printing notes.


### Step 5: Fit the cable plug

Slip the plug sideways over the speaker cable using its slit and press it into the opening from the display side until it clicks in. It seals the speaker chamber.


### Step 6: Slide in and lock the sensor

Slide the board into the groove on the left from the front: **chip facing outwards** towards the slots, solder joints to the front, wires inwards. Then press the latch in front of it with the teeth towards the board until it clicks in. The teeth sit between the wires.

![Section of the sensor position seen from above: outside on the left, display at the bottom](bilder/sensor_schnitt.png)
*Section of the sensor position seen from above: outside on the left, display at the bottom*

1. Ventilation slots in the side wall
2. Sensor chip, facing outwards
3. Board
4. Solder joint on the front, kept flat
5. Wire, runs from the back straight into the interior
6. Sensor latch
7. Display, secures the latch from the front

To release it, pull the latch out by its inner end with tweezers. The latch can also be left out: the display and the wires then hold the sensor in position.


### Step 7: Route and connect the wires

![View from the front without the display](bilder/innen.png)
*View from the front without the display*

![The same area on the real device, without the sensor latch and still without the cable plug](bilder/foto_innen.jpg)
*The same area on the real device, without the sensor latch and still without the cable plug*

1. Sensor latch in front of the board
2. Sensor wires
3. Cable plug in the feed-through
4. USB-C hole

Connect the sensor and speaker plugs to the display. Lay the wires flat in the 5 mm deep space, not on the rim. **At the top the space is only about 2 mm deep**, so do not route any wires there.


### Step 8: Press in the display

USB side to the right, position it straight and press evenly along the edge until the glass is flush with the front. Do not trap any wires. Use a small suction cup to take it out again.


### Step 9: Glue on the feet

Glue the four TPU feet into the recesses in the base, chamfer facing down, with double-sided tape or a TPU-compatible adhesive. They keep the bass reflex port in the base clear.


### Step 10: Connect and check

Only now plug the USB cable in through the hole on the right. The power supply must deliver **at least 2 A, preferably 3 A** (see chapter 8).

- The Wi-Fi symbol turns green
- Indoor temperature and humidity appear at the top left
- Switch on **Testlauf** (test run) in Home Assistant: ring, colours, bell and acknowledging work
- With no sound playing, the speaker is silent and stays cool

![Fully assembled, USB-C on the right side](bilder/foto_rechts.jpg)
*Fully assembled, USB-C on the right side*


## 8. List of all parts

Everything needed for one device. The print files are in the folder `CAD/Guition480_Gehaeuse/Druckteile`.


### Buy: electronics

| Picture | Part | Quantity | Source | Where? |
|---|---|---|---|---|
| ![Display](bilder/klein_display.png) | **Display** Guition ESP32-S3-4848S040, 4 inch, 480 × 480, with touch | 1 | Buy | AliExpress, search term `ESP32-S3-4848S040`; [manufacturer’s page](https://www.guition.com/esp32-display-module/4-inch-esp32s3-display-module) |
| ![SHT3x sensor board](bilder/klein_sensor.png) | **Temperature and humidity sensor** SHT31 (SHT3x), board 10.5 × 13 mm, I²C | 1 | Buy | [Amazon Germany (B0FPQRBJ64)](https://www.amazon.de/dp/B0FPQRBJ64) |
| ![Speaker](bilder/klein_lautsprecher.png) | **Speaker** Ø 40 mm, 20 mm deep, 8 Ω, 3 W | 1 | Buy | [Amazon Germany (B0DW5CZZM8)](https://www.amazon.de/dp/B0DW5CZZM8) |
| ![Power supply](bilder/klein_netzteil.svg) | **Power supply** USB-C, 5 V, at least 2 A, preferably 3 A, e.g. Raspberry Pi 15W USB-C Power Supply | 1 | Buy | [BerryBase (Germany)](https://www.berrybase.de/offizielles-raspberry-pi-usb-c-netzteil-5-1v-3-0a-eu-schwarz); [manufacturer’s page](https://www.raspberrypi.com/products/type-c-power-supply/) |
| ![Cable with 4-pin plug](bilder/klein_kabel4.svg) | **JST plug, 4 pins**, 1 mm pitch, with cable: for the sensor | 1 | Buy | Electronics retailer, preferably **pre-crimped** with cable; search term “JST SH 1.0 mm 4-pin with cable” |
| ![Cable with 2-pin plug](bilder/klein_kabel2.svg) | **JST plug, 2 pins**, 1 mm pitch, with cable approx. 1 × 2 mm: for the speaker | 1 | Buy | Electronics retailer, preferably **pre-crimped** with cable; search term “JST SH 1.0 mm 2-pin with cable” |
| ![Insulated wire](bilder/klein_draht.svg) | **Thin insulated wire** for the 3.3 V bridge | 1 short piece | Buy | Electronics retailer or spares box |


### Print yourself: enclosure

| Picture | Part | Quantity | Source | Material and file |
|---|---|---|---|---|
| ![Stand](bilder/klein_staender.png) | **Stand** | 1 | Print yourself | PETG, `Staender.step` |
| ![Cover](bilder/klein_cover.png) | **Cover** with speaker grille | 1 | Print yourself | PETG, `Cover.step` |
| ![Speaker gasket](bilder/klein_dichtung.png) | **Speaker gasket** | 1 | Print yourself | TPU, `Dichtung_LS_TPU.step` |
| ![Cable plug](bilder/klein_kabelstopfen.png) | **Cable plug** | 1 | Print yourself | TPU, `Kabelstopfen_TPU.step` |
| ![Sensor latch](bilder/klein_sensorriegel.png) | **Sensor latch**, can be omitted | 1 | Print yourself | TPU, `Sensorriegel_TPU.step` |
| ![Foot](bilder/klein_fuss.png) | **Foot** | 4 | Print yourself | TPU, `Fuss_TPU.step` |


### Buy: consumables

| Picture | Part | Quantity | Source | Where? |
|---|---|---|---|---|
| ![PETG filament spool](bilder/klein_petg.svg) | **PETG filament** for stand and cover | 1 spool | Buy | 3D printing retailer |
| ![TPU filament spool](bilder/klein_tpu.svg) | **TPU filament** 85A–95A for gasket, cable plug, sensor latch and feet | small amount | Buy | 3D printing retailer |
| ![Super glue](bilder/klein_kleber.svg) | **Super glue** for fixing the cover | a few drops | Buy | any |
| ![Double-sided tape](bilder/klein_klebeband.svg) | **Double-sided tape** or TPU-compatible glue for the feet | 4 small pieces | Buy | any |
