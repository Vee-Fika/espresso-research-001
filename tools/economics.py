"""Compare full matched service blocks. Inputs are measured totals or labelled scenarios."""
import csv
import sys
import math
from pathlib import Path

NUMERIC = ("orders", "prep_person_min", "service_person_min", "cleanup_person_min",
           "coffee_consumed_g", "milk_consumed_ml", "coffee_nzd_per_kg", "milk_nzd_per_l",
           "loaded_wage_nzd_per_hr", "other_variable_nzd", "fixed_equipment_nzd_per_block",
           "paid_roster_person_min")

def calculate(row):
    v = {key: float(row[key]) for key in NUMERIC}
    if any(not math.isfinite(n) or n < 0 for n in v.values()):
        raise ValueError("Inputs must be finite and nonnegative.")
    if not v["orders"] or not v["orders"].is_integer():
        raise ValueError("Orders must be a positive whole number.")
    active = sum(v[k] for k in ("prep_person_min", "service_person_min", "cleanup_person_min"))
    if active > v["paid_roster_person_min"]:
        raise ValueError("Active person-minutes cannot exceed paid roster person-minutes.")
    ingredients = (v["coffee_consumed_g"] / 1000 * v["coffee_nzd_per_kg"]
                   + v["milk_consumed_ml"] / 1000 * v["milk_nzd_per_l"])
    wages = v["paid_roster_person_min"] / 60 * v["loaded_wage_nzd_per_hr"]
    cost = ingredients + wages + v["other_variable_nzd"] + v["fixed_equipment_nzd_per_block"]
    return {"workflow": row["workflow"], "orders": v["orders"], "active_person_min": active,
            "ingredients": ingredients, "paid_wage": wages, "total": cost,
            "per_order": cost / v["orders"]}

def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        items = [calculate(row) for row in csv.DictReader(f)]
    if not items:
        raise ValueError("No workflow rows.")
    if len({r["orders"] for r in items}) != 1:
        raise ValueError("Use matched order counts; mix and arrival pattern also must match.")
    base = items[0]
    print("NZD ex-GST | matched order count only; verify same mix, quality and arrival pattern.")
    print("Actual payroll based on entered paid roster minutes, not task minutes.")
    print("Synthetic rows are illustrations, not evidence.")
    for r in items:
        print(f'{r["workflow"]}: {r["active_person_min"]:.1f} active person-min, '
              f'{base["active_person_min"] - r["active_person_min"]:+.1f} min released vs baseline; '
              f'ingredients ${r["ingredients"]:.2f}; payroll ${r["paid_wage"]:.2f}; '
              f'block cost ${r["total"]:.2f} (${r["per_order"]:.3f}/order); '
              f'cost saving vs baseline ${base["total"] - r["total"]:+.2f}')
    return items

if __name__ == "__main__":
    main(Path(sys.argv[1]))
