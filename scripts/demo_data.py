"""Single fictional dataset for previews and maintainers' financial validation."""
import csv
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_demo(path=None):
    with Path(path or ROOT / "demo/hotel-demo.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    result = {}
    for row in rows:
        scenario = row["scenario"]
        if scenario in result:
            raise ValueError("Scénario de démonstration dupliqué.")
        for key in row.keys() - {"hotel", "period", "scenario"}:
            row[key] = Decimal(row[key])
            if not row[key].is_finite():
                raise ValueError("Nombre de démonstration non fini.")
        if not 0 < row["rooms_available"] or not 0 <= row["rooms_sold"] <= row["rooms_available"]:
            raise ValueError("Chambres de démonstration incohérentes.")
        if row["room_revenue_eur"] + row["fb_revenue_eur"] + row["other_revenue_eur"] != row["total_revenue_eur"]:
            raise ValueError("CA départemental différent du CA total.")
        row["occupancy_pct"] = row["rooms_sold"] / row["rooms_available"] * 100
        row["adr_eur"] = row["room_revenue_eur"] / row["rooms_sold"] if row["rooms_sold"] else None
        row["revpar_eur"] = row["room_revenue_eur"] / row["rooms_available"]
        row["gop_margin_pct"] = row["gop_eur"] / row["total_revenue_eur"] * 100 if row["total_revenue_eur"] else None
        row["fb_cost_pct"] = row["fb_cost_eur"] / row["fb_revenue_eur"] * 100 if row["fb_revenue_eur"] else None
        result[scenario] = row
    if set(result) != {"actual", "budget", "n-1"}:
        raise ValueError("Scénarios requis : actual, budget, n-1.")
    return result


def format_fr(value, decimals=2):
    if value is None:
        return "N/A"
    return f"{value:,.{decimals}f}".replace(",", " ").replace(".", ",")
