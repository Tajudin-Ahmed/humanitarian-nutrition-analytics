-- District vulnerability ranking
SELECT
    fs.district,
    AVG(fs.food_insecurity_pct) AS avg_food_insecurity,
    AVG(mp.sorghum_price_usd_per_kg) AS avg_sorghum_price,
    AVG(sc.stockout_days) AS avg_stockout_days
FROM food_security fs
JOIN market_prices mp USING (district, month)
JOIN supply_chain sc USING (district, month)
GROUP BY fs.district
ORDER BY avg_food_insecurity DESC;

-- CMAM performance and supply risk
SELECT
    cp.district,
    cp.month,
    cp.recovery_rate,
    sc.on_time_delivery_rate,
    sc.stockout_days,
    CASE
        WHEN cp.recovery_rate < 0.75 OR sc.stockout_days > 5 THEN 'High Risk'
        WHEN cp.recovery_rate < 0.80 OR sc.stockout_days > 3 THEN 'Moderate Risk'
        ELSE 'Low Risk'
    END AS operational_risk
FROM cmam_program cp
JOIN supply_chain sc USING (district, month)
ORDER BY cp.month, cp.district;

-- OTP admissions trend by state
SELECT
    fs.state,
    fs.month,
    SUM(cp.admissions_u5) AS total_admissions
FROM food_security fs
JOIN cmam_program cp USING (district, month)
GROUP BY fs.state, fs.month
ORDER BY fs.state, fs.month;
