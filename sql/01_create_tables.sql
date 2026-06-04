-- Healthcare Member Adherence Analytics Project
-- Database: SQL Server / PostgreSQL compatible with minor data type edits

CREATE TABLE members (
    member_id VARCHAR(20) PRIMARY KEY,
    age INT,
    gender VARCHAR(20),
    county VARCHAR(50),
    plan_type VARCHAR(50),
    risk_score DECIMAL(5,2),
    enrollment_date DATE,
    primary_condition VARCHAR(50)
);

CREATE TABLE providers (
    provider_id VARCHAR(20) PRIMARY KEY,
    provider_name VARCHAR(100),
    specialty VARCHAR(50),
    county VARCHAR(50),
    network_tier VARCHAR(50)
);

CREATE TABLE claims (
    claim_id VARCHAR(20) PRIMARY KEY,
    member_id VARCHAR(20),
    provider_id VARCHAR(20),
    service_date DATE,
    service_type VARCHAR(50),
    allowed_amount DECIMAL(12,2),
    paid_amount DECIMAL(12,2)
);

CREATE TABLE medication_fills (
    fill_id VARCHAR(20) PRIMARY KEY,
    member_id VARCHAR(20),
    medication_name VARCHAR(100),
    drug_class VARCHAR(50),
    fill_date DATE,
    days_supply INT,
    pharmacy_channel VARCHAR(50)
);

CREATE TABLE outreach (
    outreach_id VARCHAR(20) PRIMARY KEY,
    member_id VARCHAR(20),
    outreach_date DATE,
    channel VARCHAR(50),
    outcome VARCHAR(50)
);
