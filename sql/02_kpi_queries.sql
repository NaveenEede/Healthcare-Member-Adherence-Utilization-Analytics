-- KPI 1: Overall medication adherence rate using PDC threshold >= 80%
WITH pdc AS (
    SELECT
        member_id,
        SUM(days_supply) AS total_days_supply,
        CASE WHEN SUM(days_supply) / 365.0 > 1 THEN 1 ELSE SUM(days_supply) / 365.0 END AS pdc_rate
    FROM medication_fills
    GROUP BY member_id
)
SELECT
    COUNT(*) AS total_members,
    SUM(CASE WHEN pdc_rate >= 0.80 THEN 1 ELSE 0 END) AS adherent_members,
    ROUND(100.0 * SUM(CASE WHEN pdc_rate >= 0.80 THEN 1 ELSE 0 END) / COUNT(*), 2) AS adherence_rate_pct
FROM pdc;

-- KPI 2: Adherence by condition and plan type
WITH pdc AS (
    SELECT member_id,
           CASE WHEN SUM(days_supply) / 365.0 > 1 THEN 1 ELSE SUM(days_supply) / 365.0 END AS pdc_rate
    FROM medication_fills
    GROUP BY member_id
)
SELECT
    m.primary_condition,
    m.plan_type,
    COUNT(*) AS members,
    ROUND(AVG(p.pdc_rate), 3) AS avg_pdc,
    ROUND(100.0 * SUM(CASE WHEN p.pdc_rate >= 0.80 THEN 1 ELSE 0 END) / COUNT(*), 2) AS adherence_rate_pct
FROM members m
JOIN pdc p ON m.member_id = p.member_id
GROUP BY m.primary_condition, m.plan_type
ORDER BY adherence_rate_pct ASC;

-- KPI 3: ER and inpatient utilization by adherence status
WITH pdc AS (
    SELECT member_id,
           CASE WHEN SUM(days_supply) / 365.0 > 1 THEN 1 ELSE SUM(days_supply) / 365.0 END AS pdc_rate
    FROM medication_fills
    GROUP BY member_id
), utilization AS (
    SELECT
        member_id,
        SUM(CASE WHEN service_type = 'Emergency' THEN 1 ELSE 0 END) AS er_visits,
        SUM(CASE WHEN service_type = 'Inpatient' THEN 1 ELSE 0 END) AS inpatient_visits,
        SUM(allowed_amount) AS total_allowed_amount
    FROM claims
    GROUP BY member_id
)
SELECT
    CASE WHEN p.pdc_rate >= 0.80 THEN 'Adherent' ELSE 'Non-Adherent' END AS adherence_status,
    COUNT(*) AS members,
    ROUND(AVG(u.er_visits), 2) AS avg_er_visits,
    ROUND(AVG(u.inpatient_visits), 2) AS avg_inpatient_visits,
    ROUND(AVG(u.total_allowed_amount), 2) AS avg_claim_cost
FROM pdc p
LEFT JOIN utilization u ON p.member_id = u.member_id
GROUP BY CASE WHEN p.pdc_rate >= 0.80 THEN 'Adherent' ELSE 'Non-Adherent' END;

-- KPI 4: Outreach effectiveness by channel
SELECT
    channel,
    COUNT(*) AS outreach_attempts,
    SUM(CASE WHEN outcome = 'Reached' THEN 1 ELSE 0 END) AS successful_contacts,
    ROUND(100.0 * SUM(CASE WHEN outcome = 'Reached' THEN 1 ELSE 0 END) / COUNT(*), 2) AS contact_rate_pct
FROM outreach
GROUP BY channel
ORDER BY contact_rate_pct DESC;
