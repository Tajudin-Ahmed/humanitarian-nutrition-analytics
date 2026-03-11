"""Generate synthetic humanitarian nutrition analytics datasets.

This script creates raw datasets and a processed merged dataset used by the
SQL, notebook, and dashboard workflow.
"""

from __future__ import annotations

import csv
import random
from collections import defaultdict
from datetime import date
from pathlib import Path


def month_range(start_year: int, start_month: int, periods: int) -> list[str]:
    months = []
    year, month = start_year, start_month
    for _ in range(periods):
        months.append(f"{year:04d}-{month:02d}")
        month += 1
        if month > 12:
            month = 1
            year += 1
    return months


def ensure_dirs() -> None:
    Path("data/raw").mkdir(parents=True, exist_ok=True)
    Path("data/processed").mkdir(parents=True, exist_ok=True)


def write_csv(path: str, headers: list[str], rows: list[list]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


def generate_food_security(districts: list[str], n_households: int) -> list[list]:
    rows = []
    for i in range(1, n_households + 1):
        district = random.choice(districts)
        fcs = round(max(10.0, min(90.0, random.gauss(45, 12))), 1)
        rcsi = random.randint(0, 24)
        hdds = random.randint(3, 11)
        assistance_received = random.choice(["Yes", "No"])
        rows.append([f"HH{i:05d}", district, fcs, rcsi, hdds, assistance_received])
    return rows


def generate_cmam(facilities: list[str], months: list[str]) -> list[list]:
    rows = []
    for facility in facilities:
        for month in months:
            admissions = random.randint(20, 80)
            recovered = random.randint(int(admissions * 0.6), admissions)
            defaulted = random.randint(0, max(1, int(admissions * 0.2)))
            deaths = random.randint(0, max(1, int(admissions * 0.05)))
            rows.append([facility, month, admissions, recovered, defaulted, deaths])
    return rows


def generate_market(districts: list[str], commodities: list[str], months: list[str]) -> list[list]:
    rows = []
    for month in months:
        for market in districts:
            for commodity in commodities:
                price = round(random.uniform(20, 50), 1)
                rows.append([market, commodity, price, month])
    return rows


def generate_supply(warehouses: list[str], commodities: list[str], months: list[str]) -> list[list]:
    rows = []
    for month in months:
        for wh in warehouses:
            for commodity in commodities:
                stock_on_hand = random.randint(500, 2000)
                monthly_distribution = random.randint(100, 500)
                rows.append([wh, commodity, stock_on_hand, monthly_distribution, month])
    return rows


def generate_processed(
    food_rows: list[list], cmam_rows: list[list], market_rows: list[list], supply_rows: list[list], months: list[str]
) -> list[list]:
    district_stats: dict[str, list[float]] = defaultdict(list)
    district_rcsi: dict[str, list[int]] = defaultdict(list)
    district_hdds: dict[str, list[int]] = defaultdict(list)
    district_assist: dict[str, list[int]] = defaultdict(list)

    for _, district, fcs, rcsi, hdds, assist in food_rows:
        district_stats[district].append(float(fcs))
        district_rcsi[district].append(int(rcsi))
        district_hdds[district].append(int(hdds))
        district_assist[district].append(1 if assist == "Yes" else 0)

    cmam_by_month: dict[str, list[list]] = defaultdict(list)
    for row in cmam_rows:
        cmam_by_month[row[1]].append(row)

    market_by_dm: dict[tuple[str, str], list[float]] = defaultdict(list)
    for district, _, price, month in market_rows:
        market_by_dm[(district, month)].append(float(price))

    supply_by_month: dict[str, list[list]] = defaultdict(list)
    for row in supply_rows:
        supply_by_month[row[4]].append(row)

    merged = []
    for district in sorted(district_stats.keys()):
        for month in months:
            cmam_m = cmam_by_month[month]
            admissions = sum(r[2] for r in cmam_m)
            recovered = sum(r[3] for r in cmam_m)
            defaulted = sum(r[4] for r in cmam_m)
            deaths = sum(r[5] for r in cmam_m)
            recovery_rate = round((recovered / admissions * 100) if admissions else 0, 1)
            default_rate = round((defaulted / admissions * 100) if admissions else 0, 1)
            avg_price = round(sum(market_by_dm[(district, month)]) / len(market_by_dm[(district, month)]), 2)

            supply_m = supply_by_month[month]
            total_stock = sum(r[2] for r in supply_m)
            total_distribution = sum(r[3] for r in supply_m)
            months_of_stock = round(total_stock / total_distribution, 2) if total_distribution else 0

            avg_fcs = round(sum(district_stats[district]) / len(district_stats[district]), 1)
            avg_rcsi = round(sum(district_rcsi[district]) / len(district_rcsi[district]), 1)
            avg_hdds = round(sum(district_hdds[district]) / len(district_hdds[district]), 1)
            assist_coverage = round(sum(district_assist[district]) / len(district_assist[district]) * 100, 1)

            risk_level = "High" if avg_fcs < 35 or avg_rcsi > 15 or avg_price > 42 else "Moderate" if avg_fcs < 42 else "Low"

            merged.append(
                [
                    district,
                    month,
                    avg_fcs,
                    avg_rcsi,
                    avg_hdds,
                    assist_coverage,
                    admissions,
                    recovered,
                    defaulted,
                    deaths,
                    recovery_rate,
                    default_rate,
                    avg_price,
                    total_stock,
                    total_distribution,
                    months_of_stock,
                    risk_level,
                ]
            )
    return merged


def main() -> None:
    random.seed(42)

    districts = ["Jigjiga", "Kebribeyah", "Awbare", "Gode", "Shilabo", "Degehabur", "Afdem", "Aysha"]
    commodities = ["Sorghum", "Wheat Flour", "Cooking Oil"]
    warehouses = ["WH1", "WH2", "WH3"]
    facilities = ["OTP-01", "OTP-02", "OTP-03"]
    months = month_range(2024, 1, 24)

    ensure_dirs()

    food_rows = generate_food_security(districts, n_households=10000)
    cmam_rows = generate_cmam(facilities, months)
    market_rows = generate_market(districts, commodities, months)
    supply_rows = generate_supply(warehouses, commodities, months)

    write_csv(
        "data/raw/food_security.csv",
        ["household_id", "district", "fcs", "rcsi", "hdds", "assistance_received"],
        food_rows,
    )
    write_csv(
        "data/raw/cmam_program.csv",
        ["facility", "month", "admissions", "recovered", "defaulted", "deaths"],
        cmam_rows,
    )
    write_csv("data/raw/market_prices.csv", ["market", "commodity", "price", "month"], market_rows)
    write_csv(
        "data/raw/supply_chain.csv",
        ["warehouse", "commodity", "stock_on_hand", "monthly_distribution", "month"],
        supply_rows,
    )

    merged_rows = generate_processed(food_rows, cmam_rows, market_rows, supply_rows, months)
    write_csv(
        "data/processed/merged_dataset.csv",
        [
            "district",
            "month",
            "avg_fcs",
            "avg_rcsi",
            "avg_hdds",
            "assistance_coverage_pct",
            "cmam_admissions",
            "cmam_recovered",
            "cmam_defaulted",
            "cmam_deaths",
            "recovery_rate_pct",
            "default_rate_pct",
            "avg_market_price",
            "stock_on_hand",
            "monthly_distribution",
            "months_of_stock",
            "risk_level",
        ],
        merged_rows,
    )

    print("All datasets generated successfully.")
    print(f"Generated on: {date.today().isoformat()}")


if __name__ == "__main__":
    main()
