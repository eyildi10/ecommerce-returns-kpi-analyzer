from pathlib import Path
from load_and_clean import clean_orders, load_orders
from metrics import calculate_overview_kpis, group_return_metrics


def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    data_path = base_dir / "data" / "orders_sample.csv"

    raw_df = load_orders(data_path)
    clean_df = clean_orders(raw_df)

    kpis = calculate_overview_kpis(clean_df, handling_cost_per_return=4.50)
    print("=== Gesamt-KPIs ===")
    for key, value in kpis.items():
        print(f"{key}: {value}")

    print("\n=== Retouren nach Kategorie ===")
    print(group_return_metrics(clean_df, "category").to_string(index=False))

    print("\n=== Retouren nach Versandart ===")
    print(group_return_metrics(clean_df, "shipping_method").to_string(index=False))


if __name__ == "__main__":
    main()
