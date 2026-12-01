# AeroPunkt – Systemkonzept

Rev. B · 21.11.2026 · Stadtklima Sensorik GmbH, Hardware-Team

## 1. Überblick

Ein Gehäuse am Mast mit Hauptplatine, PM-Sensor, LoRaWAN-Modul und Akku. Der T/rF-Sensor sitzt in einem kleinen Lamellen-Strahlungsschutz unter dem Gehäuse und ist über eine IP68-Kabelverschraubung angebunden. Zwei Varianten:

- **AP-S (Solar):** Solarpanel 1 W im Deckel.
- **AP-N (ohne Panel):** für Standorte nach A-08; Akkutausch alle 24 Monate.

Hardware und Firmware sind identisch; AP-N wird lediglich ohne Panel bestückt.

## 2. Sensorik

- **PM-Sensor:** optischer Streulichtsensor mit Lüfter, 5 V über Boost-Wandler. Stromaufnahme aus dem Akku inkl. Wandlerverlust: 75 mA. Laut Datenblatt sind nach dem Einschalten mindestens 30 s Lüfterlauf nötig, bevor die Werte stabil sind. Ablauf je Messzyklus: Sensor einschalten, 30 s laufen lassen, Messwert auslesen (ca. 1 s), Sensor abschalten.
- **Messqualität:** Low-Cost-Sensor, Indikativmessung nach A-10. Vor dem Rollout laufen 10 Geräte vier Wochen neben der amtlichen Station (Ko-Lokation); daraus ermitteln wir Kalibrierfaktoren und eine Feuchtekorrektur über den T/rF-Wert.
- **T/rF-Sensor:** digital, im belüfteten Strahlungsschutz, damit Sonneneinstrahlung die Temperaturmessung nicht verfälscht.

## 3. Funk und Firmware

- LoRaWAN-Modul (SoC, RED-zertifiziert), EU868, Klasse A, 14 dBm.
- Antenne: eigene PCB-Antenne auf der Hauptplatine. Die vom Modulhersteller freigegebene Stabantenne passt nicht ins Gehäuse. Simulierter Gewinn ca. 1 dBi.
- Payload 22 Byte, typisch SF9. Laut Abdeckungsmessung der Stadtwerke sind an allen Pilotstandorten mindestens zwei Gateways in Reichweite.
- Konfiguration (Intervall, Kalibrierfaktoren) per Downlink. Firmware-Updates bei der Wartung über den internen Programmierstecker; FUOTA über LoRaWAN prüfen wir für die Serie.

## 4. Energieversorgung

- 2× Li-Ion 18650, je 3.350 mAh, parallel → 6.700 mAh, 3,6 V nominal.
- Linearer Laderegler, CC/CV, Ladeschluss 4,20 V, max. 300 mA. Das Laden startet automatisch, sobald das Panel mehr als 4,6 V liefert – so wird auch im Winter an jedem hellen Tag nachgeladen.

Zellendaten (Datenblatt):

| Parameter | Wert |
|---|---|
| Nennkapazität | 3.350 mAh |
| Ladetemperatur | 0 … +45 °C |
| Entladetemperatur | −20 … +60 °C |
| Ladeschlussspannung | 4,20 V |

### 4.1 Energiebilanz (Zyklus 10 min, 144 Zyklen pro Tag)

| Phase | Strom | Dauer je Zyklus | Ladung je Zyklus |
|---|---|---|---|
| Schlaf (MCU, Regler, Sensoren im Standby) | 30 µA | 600 s | 18 mAs |
| Aufwachen, T/rF-Messung | 6 mA | 2 s | 12 mAs |
| PM-Messung (Auslesen) | 75 mA | 1 s | 75 mAs |
| LoRaWAN-Uplink SF9, 14 dBm | 45 mA | 0,25 s | 11,25 mAs |
| RX-Fenster | 11 mA | 0,3 s | 3,3 mAs |
| **Summe** | | | **119,55 mAs** |

Tagesverbrauch: 144 × 119,55 mAs = 17.215 mAs ≈ 4,8 mAh pro Tag.
Nutzbare Kapazität (85 %, Reserve für Alterung und Kälte): 5.695 mAh.

→ **Autonomie ohne Solar: ca. 1.190 Tage, also gut drei Jahre.** AP-N erfüllt damit das Wartungsintervall von 24 Monaten mit Reserve; bei AP-S ist das Panel praktisch nur eine Reserve.

## 5. Gehäuse

- PC/ASA-Spritzguss, lichtgrau (RAL 7035), umlaufende Silikondichtung, Deckel verschraubt.
- ePTFE-Druckausgleichselement (IP68) gegen Druckwechsel und gegen Kondensat durch den Pumpeffekt bei Temperaturwechseln.
- Der PM-Sensor sitzt im Hauptgehäuse direkt an der Bodenwand. Luftein- und -auslass sind zwei Bohrungen Ø 6 mm im Gehäuseboden, innen mit Edelstahlgewebe (Maschenweite 0,5 mm) gegen Insekten. Die Öffnungen zeigen nach unten, damit kein Regen eindringt.
- Schutzart Gesamtgerät: IP67 – bewusst über A-06 hinaus, als Verkaufsargument für weitere Kommunen.

## 6. Stückliste Pilot (je Gerät, Variante AP-S)

| Pos. | Komponente | Bezug | Lebenszyklus | Preis/Stk. |
|---|---|---|---|---|
| 1 | LoRaWAN-Modul (SoC, RED-zertifiziert) | 2 Distributoren | aktiv | 8,40 € |
| 2 | PM-Sensor, optisch mit Lüfter | nur direkt beim Hersteller | NRND | 16,90 € |
| 3 | T/rF-Sensor digital + Strahlungsschutz | Distributor | aktiv | 6,20 € |
| 4 | Li-Ion-Zellen 18650, 3.350 mAh (2 Stk.) | 2 freigegebene Hersteller | aktiv | 7,00 € |
| 5 | Solarpanel 1 W | Distributor | aktiv | 4,60 € |
| 6 | Laderegler, Boost-Wandler, Kleinteile, Leiterplatte | diverse | aktiv | 9,30 € |
| 7 | Gehäuse, Dichtung, Kabelverschraubung, ePTFE-Element | eigenes Werkzeug / Distributor | – | 11,50 € |
| | **Summe** | | | **63,90 €** |
