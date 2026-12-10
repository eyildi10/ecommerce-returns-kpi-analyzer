# E-Commerce Returns KPI Analyzer

Kleines Python-Projekt zur Bereinigung von Bestelldaten und Auswertung von Retouren-Kennzahlen (KPIs) für Business- und Data-Analytics-Anwendungsfälle.

## Problemstellung
Im E-Commerce belasten Retouren den Deckungsbeitrag nicht nur durch entgangenen Umsatz, sondern auch durch Handling- und Versandkosten. Dieses Skript bereinigt Bestelldaten und berechnet zentrale Kennzahlen nach Kategorie und Versandart.

## Berechnete KPIs
- **Retourenquote (%):** Anteil retournierter Bestellungen an allen gültigen Bestellungen.
- **Brutto-Umsatz & Retourenwert (€):** Gegenüberstellung des gesamten Bestellwerts und des retournierten Volumens.
- **Geschätzte Handling-Kosten & angepasster Netto-Wert (€):** Modellierung pauschaler Retourenkosten (standardmäßig `4,50 €` pro Retoure).
- **Dimensionale Auswertung:** Gruppierung nach Produktkategorie (`category`) und Versandart (`shipping_method`).

## Projektstruktur
- `data/orders_sample.csv` – Synthetische Beispieldaten für einen schnellen Testlauf
- `src/load_and_clean.py` – Datenimport, Typprüfung, Deduplizierung und Bereinigung
- `src/metrics.py` – KPI-Berechnung und Gruppierungen
- `src/main.py` – Einstiegspunkt für die Konsolenausgabe

## Lokales Setup
```bash
git clone <DEINE-REPO-URL>
cd ecommerce-returns-kpi-analyzer
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/main.py