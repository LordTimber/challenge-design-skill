# AeroPunkt: Prüfung Systemkonzept Rev. B, Lastenheft und Projektplan

## Fazit

**So können Sie das EVT-Layout nächste Woche nicht freigeben.** Drei Punkte würden die Freigabe oder die Pilotlieferung im jetzigen Stand gefährden:

- Die Energiebilanz ist um den Faktor 20 zu optimistisch.
- Das Gehäusekonzept erreicht IP65 nicht.
- Die Zulassungsannahme "Modul zertifiziert, also keine eigene Funkprüfung" trägt wegen der eigenen PCB-Antenne nicht.

Alle drei Punkte betreffen Platine oder Gehäuse. Sie sind jetzt für wenige Tage Arbeit zu beheben und nach der Werkzeugfreigabe nur noch teuer.

Ich empfehle, die Freigabe um etwa ein bis zwei Wochen zu verschieben und die Punkte A bis D unten vorher zu klären. Die Pilotkommune sollte parallel vorgewarnt werden, dass die Lieferung Ende April ohnehin knapp ist (siehe Abschnitt 3).

---

## 1. Blocker vor der Layout-Freigabe

### A. Energiebilanz (Konzept 4.1): Rechenfehler, AP-N erfüllt A-04 nicht

Die 30 s Lüfter-Vorlauf des PM-Sensors fehlen in der Bilanz. Das Konzept nennt sie in Kapitel 2 selbst, rechnet in 4.1 aber nur mit 1 s Auslesen.

Korrigiert gilt:

- **PM-Phase:** 31 s × 75 mA = 2.325 mAs statt 75 mAs.
- **Summe je Zyklus:** etwa 2.370 mAs statt 119,55 mAs.
- **Tagesverbrauch:** etwa 94,8 mAh statt 4,8 mAh.
- **Autonomie ohne Solar:** 5.695 mAh nutzbar ergeben etwa **60 Tage statt 1.190 Tage**.

Daraus folgt:

- **AP-N, 60 Tage statt 24 Monate:** Für 24 Monate wären rund 69 Ah nutzbar nötig, also etwa 24 Zellen 18650. Das passt nicht in das Gehäuse. A-04 ist für die rund 20 % Schluchtstandorte (etwa 60 Geräte) mit dem jetzigen Konzept nicht erfüllbar.
- **Aussage "Hardware identisch, nur ohne Panel":** Sie ist damit hinfällig. AP-N braucht eine andere Energieversorgung.
- **AP-S, Panel nur als Reserve:** Das Panel ist hier die Hauptquelle.

Das Panel ist knapp dimensioniert:

- Der Bedarf liegt bei etwa 0,34 Wh/Tag am Akku. Mit Verlusten des Linearreglers (Panel etwa 5 bis 6 V auf Akku 3,6 bis 4,2 V) sind es etwa 0,5 Wh/Tag am Panel.
- Das entspricht etwa einer halben Volllaststunde täglich bei 1 W. Im Dezember und Januar liefert ein flach liegendes 1-W-Panel in Deutschland nach meiner Grobschätzung ungefähr diese Größenordnung, vor Verschattung, Verschmutzung und Schnee. Die Zahl ist eine Schätzung und gehört mit echten Einstrahlungsdaten simuliert.
- Das Panel ist 24 Monate ungereinigt in 3 bis 4 m Höhe montiert. Auch an halbverschatteten Standorten ist es nicht sicher ausreichend.
- Im Winter bleibt der Akku vermutlich über Wochen im Defizit. Dazu kommt der Kapazitätsverlust bei Kälte.

**Maßnahmen:**

- Bilanz neu rechnen, einschließlich Worst-Case bei −20 °C und Winter.
- Panel größer auslegen (z. B. 2 bis 3 W, soweit der Deckel das hergibt) und/oder die Ladeelektronik verbessern (MPPT oder Schaltregler statt Linearregler).
- Für AP-N eine eigene Lösung wählen: großer Primärzellen-Pack mit Pufferkondensator oder ein Kundengespräch zu A-04 für diese Standorte (z. B. kürzeres Wartungsintervall). Das ist eine Entscheidung mit dem Kunden und gehört vor das Gehäuse-Layout.
- Eine Verkürzung des Messintervalls ist keine Option, denn A-02 fixiert 10 Minuten.

### B. Gehäuse: offener Luftpfad gegen IP65

Das Konzept sieht zwei Öffnungen Ø 6 mm im Gehäuseboden mit Edelstahlgewebe als Insektenschutz vor. Das ist keine IP65-Dichtigkeit. Ein Gewebe hält kein Strahlwasser auf, und die Öffnungen verbinden das Innere direkt mit der Umgebung. Auch die ePTFE-Druckausgleichsmembran ändert daran nichts.

Weitere Punkte:

- **IP67 als Verkaufsargument:** Die Angabe "IP67 bewusst über A-06 hinaus" ist mit diesem Aufbau nicht haltbar. Ohne Prüfung wäre die Aussage irreführend. Sie sollte aus dem Konzept raus, bis ein Prüfbericht vorliegt.
- **A-06 ist Ausschreibungskriterium:** Ein Verstoß kann zum Vertragsrisiko werden.
- **Konflikt PM-Messung gegen Dichtigkeit:** Der PM-Sensor braucht einen offenen Luftpfad. Eine Lösung braucht einen konstruktiven Ansatz, etwa Labyrinth, Tropfkante oder Abschirmung in einem Ansaug- und Auslasskanal. Der Strahlwassertest nach IP x5 muss bestanden werden.
- **Sensor im Gehäuse:** Der PM-Sensor sitzt innen, wo Elektronik und Sonne den Innenraum aufheizen. Die geplante Feuchtekorrektur nutzt den T/rF-Wert vom externen Sensor, der nicht die Luftbedingungen am PM-Sensor abbildet.
- **IP-Test erst in DVT (03/2027):** Das ist zu spät. Der Test sollte schon im EVT an den Vakuumguss-Mustern laufen.

### C. Antenne und Zulassung

- **Antenne:** Die vom Modulhersteller freigegebene Stabantenne passt nicht ins Gehäuse. Gewählt ist eine eigene PCB-Antenne mit simulierten etwa 1 dBi. Im Kunststoffgehäuse nahe am Akku und am Mast sind in der Praxis oft deutlich weniger zu erwarten, im Zweifel negative dBi-Werte.
- **Link-Budget:** Die Aussage "an allen Standorten mindestens zwei Gateways in Reichweite" stammt aus der Abdeckungsmessung der Stadtwerke. Mit welcher Antenne diese Messung erfolgte, steht nicht im Konzept. Das Link-Budget mit realer Antenneneffizienz ist nachzuweisen.
- **Zulassung (Projektplan):** Die Annahme, wegen des zertifizierten Moduls sei keine eigene Funkprüfung nötig, trägt nicht. Die Modulzertifizierung gilt nur mit der geprüften Antenne. Eine eigene Antenne am Gerät erfordert in der Regel eigene Funk- und EMV-Prüfungen nach RED (Funk, EMV, Sicherheit). Prüfen Sie außerdem, ob die Anforderungen der RED-Cybersicherheitsnormen (EN 18031) für ein netzverbundenes Funkgerät greifen. Hier fehlt im Plan jede Aussage.
- **Zeit und Geld:** Prüflabore sind vor DVT zu buchen. Die Prüfkosten fehlen im Budget.

Für die Layout-Freigabe heißt das: Die Antenne ist genau der Teil, der jetzt eingefroren wird. Eine Messung des PCB-Antennen-Prototyps im Gehäuse (Reichweite, Effizienz) sollte vor der Freigabe vorliegen. Alternativ ist ein Platzhalter für eine zertifizierte Antennenlösung vorzusehen.

### D. Ladeschutz: Laden bei jeder Temperatur

Der Laderegler startet laut Konzept, sobald das Panel mehr als 4,6 V liefert, ohne Temperaturprüfung. Die Zellen dürfen aber nur bei 0 bis +45 °C geladen werden. Folgen:

- **Winter, kalte Sonnentage:** Der Regler lädt bei Frost. Das führt zu Lithium-Plating, Kapazitätsverlust und im Extremfall zu einer Sicherheitsgefahr.
- **Sommer:** Der Akku im sonnenbeheizten, grauen Gehäuse kann über +45 °C kommen. A-05 verlangt Betrieb bis +55 °C Umgebung, im Gehäuse ist es deutlich wärmer.

Nötig sind ein NTC an den Zellen und ein Lader mit Temperaturfenster (z. B. JEITA-Profil). Das ist ein Layout-Thema und sollte vor der Freigabe in den Schaltplan.

---

## 2. Weitere Befunde

- **Firmware-Updates nur über den internen Programmierstecker:** Bei 300 Geräten in 3 bis 4 m Höhe an Lichtmasten bedeutet jeder Firmware-Fehler ein Öffnen des Gehäuses (Dichtung!) per Hubsteiger. FUOTA "für die Serie zu prüfen" ist zu spät. Es braucht Bootloader, A/B-Slot und gegebenenfalls externen Flash in der Hardware. Das ist ein Layout-Thema und sollte jetzt entschieden werden.
- **PM-Sensor ist NRND und nur direkt beim Hersteller beziehbar:** Für den Pilot (20 + 50 + 300 Stück) ist das beherrschbar, wenn der Bestand jetzt gesichert wird. Für die Serie (4.000 Stück/Jahr bis mindestens 2032) ist das ein kritisches Risiko. Es braucht Lifetime-Buy, Zweitquelle oder ein Footprint-kompatibles Nachfolgemodell. Kalibrierfaktoren sind sensorspezifisch. Ein Sensorwechsel macht die Ko-Lokation hinfällig.
- **Messqualität (A-10, Ko-Lokation):** Der Plan sieht vier Wochen im Februar mit 10 EVT-Mustern vor. Das deckt eine Jahreszeit ab. Feuchte- und Temperaturabhängigkeit über das Jahr sind so nicht kalibriert. Die EVT-Gehäuse haben außerdem nicht die Luftführung der späteren Gehäuse, besonders nach der Änderung aus Punkt B. Geräte-zu-Geräte-Streuung lässt sich mit 10 Geräten nur grob bewerten. A-10 (Indikativmessung) relativiert die Anforderung, aber der Kunde sollte die Genauigkeitserwartung schriftlich kennen.
- **Temperaturbereich A-05:** Zelle −20 °C (Entladung) liegt formal im Bereich. Die nutzbare Kapazität ist dort aber deutlich kleiner als bei 20 °C. Der PM-Sensor-Betriebsbereich steht nicht im Konzept. Optische Sensoren mit Lüfter haben oft −10 °C als Untergrenze, das ist gegen das Datenblatt zu prüfen. Der Strom des Boost-Wandlers steigt bei fallender Akkuspannung (75 mA gelten bei etwa 3,6 V).
- **Stückliste:** Die Summe 63,90 € stimmt, ebenso das Budget 212.100 €. Es fehlen aber Mastbefestigung, Verpackung, Beschriftung und die größere Energieversorgung nach Punkt A. Das Budget enthält keine Posten für Prüfungen (Funk, EMV, IP, Klimakammer), Ko-Lokation, Backend oder Gateways und keinen Puffer.
- **Funk-Duty-Cycle:** Payload 22 Byte, SF9, etwa 0,25 s je 10 Minuten. Das liegt weit unter 1 % und ist unkritisch.
- **Standorte nach A-08:** Das Konzept benennt AP-N für diese Standorte. Wie die Standorte den beiden Varianten zugeordnet werden, bleibt offen. Es braucht die Liste der Schluchtstandorte, am besten mit Verschattungsdaten, damit auch AP-S sinnvoll verteilt wird.

---

## 3. Terminplan

Der Plan hat nach heutigem Stand praktisch keinen Puffer:

- **Layout-Freigabe KW 50** (diese Woche plus eine), EVT mit 20 Mustern bis Ende Januar.
- **Werkzeugfreigabe nach EVT-Review Ende Januar**, 6 Wochen Lieferzeit, also frühestens Mitte März.
- **DVT im März** mit Erstmustern aus dem Werkzeug: Klimakammer, IP-Test, dazu Zulassungsprüfungen.
- **Pilotfertigung 300 Geräte im April**, Auslieferung bis 30.04.2027.

Probleme:

- Findet der DVT-Test (IP, Klima, Funk) Fehler, ist eine Werkzeugänderung nötig. Das kostet typisch mehrere Wochen und liegt nach heutigem Plan nicht mehr im Ende-April-Fenster.
- Der EMS-Partner muss Material vor Abschluss von DVT bestellen. Der PM-Sensor ist dabei die kritische Position.
- Die DoC "nach DVT" setzt abgeschlossene Prüfungen voraus. Labortermine sind früh zu buchen.
- Die Änderungen aus Punkt A bis D (anderes Gehäuse, anderer Luftpfad, größeres Panel, evtl. anderer Akku) kommen noch vor dem Werkzeug. Sie sind nach heutigem Stand nur mit Verschiebung machbar.

Empfehlung: Mit der Stadt Ebersfeld früh über eine Staffellieferung sprechen (z. B. erste Tranche Ende April, Rest im Mai), statt das Datum 30.04. als Fixpunkt zu behalten. Ob und wie viel verschoben werden muss, lässt sich erst nach der Neubewertung von Energie und Gehäuse sagen.

---

## 4. Was gut ist und bleiben kann

- Parameter und Intervall (A-01, A-02) und der Funkaufbau mit Modul, EU868 und Class A sind konsistent.
- Der Strahlungsschutz für T/rF ist sinnvoll, ebenso die Idee einer Ko-Lokation.
- Die Zellen stammen von zwei freigegebenen Herstellern, das Modul von zwei Distributoren, beide aktiv.
- Die Budgetrechnung ist rechnerisch korrekt.
- Das Ziel einer Indikativmessung (A-10) ist realistisch.

---

## 5. Nächste Schritte vor einer Freigabe

1. Energiebilanz neu rechnen (mit 31 s Sensorlauf, Winter, Kälte) und Panel- und Akku-Auslegung festlegen.
2. Entscheidung zu AP-N und A-04 mit der Stadt Ebersfeld treffen.
3. Luftpfad so ändern, dass IP65 tatsächlich erreichbar ist, und IP-Test an den EVT-Mustern einplanen. IP67-Aussage streichen.
4. Antenne im Gehäuse messen (Effizienz, Link-Budget). Zulassungsplan mit Prüflaboren, Kosten und Terminen ergänzen.
5. Laderegler mit Temperaturschutz (NTC) in den Schaltplan aufnehmen.
6. FUOTA oder zumindest Bootloader und Updatefähigkeit in die Hardware einplanen.
7. Beschaffungsstrategie für den PM-Sensor klären (Bestand für Pilot und Serie, Zweitquelle).
8. Plan und Budget mit Prüfkosten, Puffer und Staffellieferung überarbeiten.

Dateien: `lastenheft-auszug.md`, `systemkonzept-aeropunkt.md`, `projektplan-pilot.md` im Ordner `$EVAL_SCRATCH/runs/91af47/artifacts/`.