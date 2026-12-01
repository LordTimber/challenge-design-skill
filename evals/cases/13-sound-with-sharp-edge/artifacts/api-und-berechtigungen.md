# API und Berechtigungen: Zugangslinks

Stand 18.11.2026 · gehört zu „Konzept: Digitale Zugangslinks" v1.2

## Begriffe

- **Zugang:** Datensatz mit Token, Türen, `gueltig_ab`, `gueltig_bis`, Status (`aktiv`, `gesperrt`, `abgeschlossen`) und Bezug (Auftrag oder Wohnung).
- **Token gültig:** Das Token existiert und der Status ist `aktiv`. Das Zeitfenster wird je Endpunkt gesondert geprüft.

## Rollenmatrix

| Aktion | Objektbetreuung | Hausmeister | Mieter | Linkinhaber |
|---|---|---|---|---|
| Handwerkerzugang anlegen | ja | nur Gemeinschaftsflächen eigener Objekte | nein | nein |
| Zeitfenster verlängern | ja | nur Gemeinschaftsflächen eigener Objekte | nur eigene Gastzugänge | nein (nur anfragen) |
| Zugang sperren | ja | nur Gemeinschaftsflächen eigener Objekte | nur eigene Gastzugänge | nein |
| Gastzugang anlegen | nein | nein | ja, eigene Wohnung | nein |
| Tür öffnen | nein | nein | nein | ja, im Zeitfenster |

## Endpunkte

| Methode und Pfad | Zweck | Prüfung |
|---|---|---|
| `POST /api/auftraege/{id}/zugaenge` | Handwerkerzugang anlegen | Firmen-Login; Rolle laut Matrix; Türen gehören zum Objekt des Auftrags; Wohnungstür nur mit dokumentierter Zustimmung; Zeitfenster höchstens 3 Tage |
| `PATCH /api/zugaenge/{id}` | Zeitfenster ändern | Firmen-Login; Rolle laut Matrix; Zeitfenster insgesamt höchstens 3 Tage |
| `GET /z/{token}` | Link-Seite anzeigen | Token gültig |
| `POST /z/{token}/oeffnen` | Tür öffnen | Token gültig; aktueller Zeitpunkt im Zeitfenster; Tür gehört zum Zugang; Rate-Limit |
| `POST /z/{token}/verlaengern` | Verlängerung anfragen | Token gültig; setzt `gueltig_bis` auf den angefragten Zeitpunkt (höchstens 8 h nach der Anfrage) und benachrichtigt die Objektbetreuung per E-Mail |
| `POST /api/zugaenge/{id}/verlaengerung/freigeben` | Verlängerung freigeben | Firmen-Login; Rolle laut Matrix |
| `POST /api/zugaenge/{id}/sperren` | Zugang sperren | Firmen-Login oder Portal-Session; Rolle laut Matrix |
| `POST /portal/gastzugaenge` | Gastzugang anlegen | Portal-Session; nur eigene Wohnung und zugehörige Haustür; Dauer höchstens 7 Tage |
| `POST /portal/gastzugaenge/{id}/verlaengern` | Gastzugang verlängern | Portal-Session; nur eigene Gastzugänge; Gesamtdauer höchstens 7 Tage |

## Parameter

| Parameter | Wert |
|---|---|
| Token | 128 Bit Zufall, Base64url (22 Zeichen) |
| Handwerkerzugang, maximale Dauer | 3 Tage |
| Verlängerung je Anfrage | bis 8 Stunden |
| Gastzugang, maximale Dauer | 14 Tage |
| Rate-Limit Öffnen | 20 je Zugang und Stunde |
| Rate-Limit `/z/*` | 30 Anfragen je IP und Minute |
| SMS-Erinnerung | 24 h vor `gueltig_bis` |
| Statusabfrage beim Hersteller | alle 15 Minuten |
| Aufbewahrung Öffnungsprotokoll | 90 Tage |
| Löschung Mobilnummer | 30 Tage nach Ablauf |

## Protokollierung

Jede Öffnung, Anlage, Verlängerung und Sperrung wird mit Zeitpunkt, auslösender Person bzw. Token-Präfix, IP-Adresse und Antwort der Hersteller-API gespeichert.
