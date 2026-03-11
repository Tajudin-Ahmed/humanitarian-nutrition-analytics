CREATE TABLE food_security (
    district TEXT NOT NULL,
    state TEXT NOT NULL,
    month DATE NOT NULL,
    ipc_phase INTEGER NOT NULL CHECK (ipc_phase BETWEEN 1 AND 5),
    food_insecurity_pct NUMERIC(5,2) NOT NULL,
    coping_index NUMERIC(5,2) NOT NULL,
    PRIMARY KEY (district, month)
);

CREATE TABLE cmam_program (
    district TEXT NOT NULL,
    month DATE NOT NULL,
    admissions_u5 INTEGER NOT NULL,
    screened_u5 INTEGER NOT NULL,
    recovery_rate NUMERIC(4,2) NOT NULL,
    PRIMARY KEY (district, month),
    FOREIGN KEY (district, month) REFERENCES food_security(district, month)
);

CREATE TABLE market_prices (
    district TEXT NOT NULL,
    month DATE NOT NULL,
    sorghum_price_usd_per_kg NUMERIC(4,2) NOT NULL,
    maize_price_usd_per_kg NUMERIC(4,2) NOT NULL,
    salt_price_usd_per_kg NUMERIC(4,2) NOT NULL,
    PRIMARY KEY (district, month),
    FOREIGN KEY (district, month) REFERENCES food_security(district, month)
);

CREATE TABLE supply_chain (
    district TEXT NOT NULL,
    month DATE NOT NULL,
    avg_lead_time_days INTEGER NOT NULL,
    stockout_days INTEGER NOT NULL,
    on_time_delivery_rate NUMERIC(4,2) NOT NULL,
    PRIMARY KEY (district, month),
    FOREIGN KEY (district, month) REFERENCES food_security(district, month)
);
