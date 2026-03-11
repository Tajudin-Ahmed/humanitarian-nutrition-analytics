-- 1) District-level food security indicators
SELECT
    district,
    AVG(fcs) AS avg_fcs,
    AVG(rcsi) AS avg_rcsi,
    AVG(hdds) AS avg_hdds,
    AVG(CASE WHEN assistance_received = 1 THEN 1 ELSE 0 END) * 100 AS assistance_coverage_pct
FROM food_security_survey fss
JOIN households h ON fss.household_id = h.household_id
JOIN districts d ON h.district_id = d.district_id
GROUP BY district
ORDER BY avg_fcs ASC;

-- 2) CMAM performance by facility and month
SELECT
    facility_id,
    month,
    admissions,
    recovered,
    defaulted,
    deaths,
    ROUND((recovered / admissions) * 100, 2) AS recovery_rate_pct,
    ROUND((defaulted / admissions) * 100, 2) AS default_rate_pct
FROM cmam_program
ORDER BY month, facility_id;

-- 3) Market price trend by district and commodity
SELECT
    district,
    commodity,
    month,
    AVG(price) AS avg_price
FROM market_prices
GROUP BY district, commodity, month
ORDER BY district, commodity, month;

-- 4) Supply chain risk (months of stock)
SELECT
    warehouse_id,
    commodity,
    month,
    stock_on_hand,
    monthly_distribution,
    ROUND(stock_on_hand / monthly_distribution, 2) AS months_of_stock,
    CASE
        WHEN stock_on_hand / monthly_distribution < 1 THEN 'High Risk'
        WHEN stock_on_hand / monthly_distribution < 2 THEN 'Moderate Risk'
        ELSE 'Low Risk'
    END AS supply_risk
FROM supply_chain
ORDER BY month, warehouse_id, commodity;
