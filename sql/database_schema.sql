-- Nutrition & Food Security Program Schema (MySQL-compatible)

CREATE TABLE districts (
    district_id INT PRIMARY KEY,
    district_name VARCHAR(50),
    region VARCHAR(50)
);

CREATE TABLE households (
    household_id VARCHAR(10) PRIMARY KEY,
    district_id INT,
    household_size INT,
    livelihood_type VARCHAR(50),
    FOREIGN KEY (district_id) REFERENCES districts(district_id)
);

CREATE TABLE food_security_survey (
    survey_id INT PRIMARY KEY AUTO_INCREMENT,
    household_id VARCHAR(10),
    survey_month DATE,
    fcs FLOAT,
    rcsi INT,
    hdds INT,
    assistance_received BOOLEAN,
    FOREIGN KEY (household_id) REFERENCES households(household_id)
);

CREATE TABLE cmam_program (
    facility_id VARCHAR(10),
    month DATE,
    admissions INT,
    recovered INT,
    defaulted INT,
    deaths INT
);

CREATE TABLE market_prices (
    market_id INT PRIMARY KEY AUTO_INCREMENT,
    district VARCHAR(50),
    commodity VARCHAR(50),
    price FLOAT,
    month DATE
);

CREATE TABLE supply_chain (
    warehouse_id VARCHAR(10),
    commodity VARCHAR(50),
    stock_on_hand INT,
    monthly_distribution INT,
    month DATE
);
