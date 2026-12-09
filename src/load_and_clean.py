from pathlib import Path
import pandas as pd


def load_orders(csv_path: str | Path) -> pd.DataFrame:
    """Lädt Bestelldaten aus einer CSV-Datei."""
    return pd.read_csv(csv_path)


def clean_orders(df: pd.DataFrame) -> pd.DataFrame:
    """Bereinigt Bestelldaten und ergänzt Hilfsspalten für die Analyse."""
    cleaned = df.copy()

    # Datums- und Zahlenfelder sauber typisieren
    cleaned["order_date"] = pd.to_datetime(cleaned["order_date"], errors="coerce")
    cleaned["order_value_eur"] = pd.to_numeric(cleaned["order_value_eur"], errors="coerce")
    cleaned["returned"] = pd.to_numeric(cleaned["returned"], errors="coerce").fillna(0).astype(int)

    # Ungültige oder negative Bestellwerte entfernen
    cleaned = cleaned.dropna(subset=["order_id", "order_date", "order_value_eur"])
    cleaned = cleaned[cleaned["order_value_eur"] > 0].copy()

    # Duplikate anhand der Bestell-ID entfernen
    cleaned = cleaned.drop_duplicates(subset=["order_id"], keep="first")

    # Retourengrund konsistent füllen
    cleaned["return_reason"] = cleaned["return_reason"].fillna("Unknown").str.strip()
    cleaned.loc[cleaned["returned"] == 0, "return_reason"] = "None"
    cleaned.loc[(cleaned["returned"] == 1) & (cleaned["return_reason"] == ""), "return_reason"] = "Unknown"

    # Zusatzspalten für Auswertungen
    cleaned["order_weekday"] = cleaned["order_date"].dt.day_name()
    cleaned["returned_value_eur"] = cleaned["order_value_eur"].where(cleaned["returned"] == 1, 0.0)

    return cleaned.reset_index(drop=True)
