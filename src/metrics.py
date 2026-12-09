import pandas as pd


def calculate_overview_kpis(df: pd.DataFrame, handling_cost_per_return: float = 4.50) -> dict[str, float | int]:
    """Berechnet zentrale Kennzahlen über alle Bestellungen."""
    total_orders = int(len(df))
    if total_orders == 0:
        return {
            "total_orders": 0,
            "returned_orders": 0,
            "return_rate_pct": 0.0,
            "gross_revenue_eur": 0.0,
            "returned_value_eur": 0.0,
            "estimated_handling_cost_eur": 0.0,
            "net_adjusted_revenue_eur": 0.0,
        }

    returned_orders = int(df["returned"].sum())
    return_rate_pct = round((returned_orders / total_orders) * 100, 2)

    gross_revenue = float(df["order_value_eur"].sum())
    returned_value = float(df["returned_value_eur"].sum())
    handling_costs = float(returned_orders * handling_cost_per_return)
    net_adjusted_revenue = float(gross_revenue - returned_value - handling_costs)

    return {
        "total_orders": total_orders,
        "returned_orders": returned_orders,
        "return_rate_pct": return_rate_pct,
        "gross_revenue_eur": round(gross_revenue, 2),
        "returned_value_eur": round(returned_value, 2),
        "estimated_handling_cost_eur": round(handling_costs, 2),
        "net_adjusted_revenue_eur": round(net_adjusted_revenue, 2),
    }


def group_return_metrics(df: pd.DataFrame, group_col: str) -> pd.DataFrame:
    """Aggregiert Bestellungen, Retourenquote und Retourenwert nach einer Dimension."""
    grouped = (
        df.groupby(group_col, dropna=False)
        .agg(
            orders=("order_id", "count"),
            returns=("returned", "sum"),
            gross_revenue_eur=("order_value_eur", "sum"),
            returned_value_eur=("returned_value_eur", "sum"),
        )
        .reset_index()
    )
    grouped["return_rate_pct"] = ((grouped["returns"] / grouped["orders"]) * 100).round(2)
    grouped["gross_revenue_eur"] = grouped["gross_revenue_eur"].round(2)
    grouped["returned_value_eur"] = grouped["returned_value_eur"].round(2)
    return grouped.sort_values(by="return_rate_pct", ascending=False).reset_index(drop=True)
