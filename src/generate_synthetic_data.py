import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)
BASE = Path(__file__).resolve().parents[1]
RAW = BASE / 'data' / 'raw'
PROCESSED = BASE / 'data' / 'processed'
RAW.mkdir(parents=True, exist_ok=True)
PROCESSED.mkdir(parents=True, exist_ok=True)

n_members = 5000
member_ids = [f'M{str(i).zfill(6)}' for i in range(1, n_members+1)]
counties = ['Dallas','Tarrant','Collin','Denton','Harris','Bexar','Travis','El Paso']
plans = ['Medicare Advantage','Medicaid','Commercial']
conditions = ['Diabetes','Hypertension','High Cholesterol','Asthma','CHF','COPD']

members = pd.DataFrame({
    'member_id': member_ids,
    'age': np.random.randint(18, 90, n_members),
    'gender': np.random.choice(['Female','Male'], n_members, p=[0.54,0.46]),
    'county': np.random.choice(counties, n_members),
    'plan_type': np.random.choice(plans, n_members, p=[0.38,0.34,0.28]),
    'risk_score': np.round(np.clip(np.random.gamma(2.2, 0.55, n_members), 0.2, 4.5), 2),
    'enrollment_date': pd.to_datetime('2024-01-01') + pd.to_timedelta(np.random.randint(0, 365, n_members), unit='D')
})
members['primary_condition'] = np.where(members['age'] > 60,
    np.random.choice(['Diabetes','Hypertension','High Cholesterol','CHF'], n_members, p=[.30,.32,.25,.13]),
    np.random.choice(conditions, n_members, p=[.18,.25,.25,.18,.07,.07]))
members.to_csv(RAW / 'members.csv', index=False)

n_providers = 120
providers = pd.DataFrame({
    'provider_id': [f'P{str(i).zfill(4)}' for i in range(1, n_providers+1)],
    'provider_name': [f'Provider Group {i}' for i in range(1, n_providers+1)],
    'specialty': np.random.choice(['Primary Care','Cardiology','Endocrinology','Pulmonology','Nephrology'], n_providers, p=[.55,.16,.14,.10,.05]),
    'county': np.random.choice(counties, n_providers),
    'network_tier': np.random.choice(['Preferred','Standard','Out-of-Network'], n_providers, p=[.45,.45,.10])
})
providers.to_csv(RAW / 'providers.csv', index=False)

# Claims
claim_rows = []
service_types = ['Office Visit','Lab','Emergency','Inpatient','Specialist','Telehealth']
for mid, age, risk in members[['member_id','age','risk_score']].itertuples(index=False):
    visits = np.random.poisson(3 + risk)
    for _ in range(visits):
        svc = np.random.choice(service_types, p=[.38,.20,.08,.04,.22,.08])
        base_cost = {'Office Visit':150,'Lab':90,'Emergency':1350,'Inpatient':8500,'Specialist':320,'Telehealth':85}[svc]
        cost = max(25, np.random.normal(base_cost * (1 + risk/5), base_cost*.35))
        claim_rows.append({
            'claim_id': f'C{len(claim_rows)+1:08d}',
            'member_id': mid,
            'provider_id': np.random.choice(providers['provider_id']),
            'service_date': pd.to_datetime('2025-01-01') + pd.to_timedelta(np.random.randint(0,365), unit='D'),
            'service_type': svc,
            'allowed_amount': round(cost,2),
            'paid_amount': round(cost*np.random.uniform(.72,.95),2)
        })
claims = pd.DataFrame(claim_rows)
claims.to_csv(RAW / 'claims.csv', index=False)

# Medication fills for chronic condition adherence
med_map = {
    'Diabetes':'Metformin', 'Hypertension':'Lisinopril', 'High Cholesterol':'Atorvastatin',
    'Asthma':'Albuterol', 'CHF':'Carvedilol', 'COPD':'Tiotropium'
}
med_rows = []
for row in members.itertuples(index=False):
    med = med_map[row.primary_condition]
    adherence_tendency = np.clip(.72 - (row.risk_score*.035) + np.random.normal(0,.12), .25, .98)
    days_covered_total = 0
    fill_date = pd.to_datetime('2025-01-01') + pd.to_timedelta(np.random.randint(0,25), unit='D')
    while fill_date <= pd.to_datetime('2025-12-31'):
        days_supply = int(np.random.choice([30,60,90], p=[.72,.18,.10]))
        if np.random.rand() < adherence_tendency:
            gap = np.random.randint(0,12)
        else:
            gap = np.random.randint(18,55)
        med_rows.append({
            'fill_id': f'F{len(med_rows)+1:08d}',
            'member_id': row.member_id,
            'medication_name': med,
            'drug_class': row.primary_condition,
            'fill_date': fill_date,
            'days_supply': days_supply,
            'pharmacy_channel': np.random.choice(['Retail','Mail Order','Specialty'], p=[.70,.25,.05])
        })
        days_covered_total += days_supply
        fill_date = fill_date + pd.to_timedelta(days_supply + gap, unit='D')
med_fills = pd.DataFrame(med_rows)
med_fills.to_csv(RAW / 'medication_fills.csv', index=False)

# Outreach interventions
outreach_rows = []
for mid in np.random.choice(member_ids, size=1800, replace=False):
    n = np.random.choice([1,2,3], p=[.65,.25,.10])
    for _ in range(n):
        outreach_rows.append({
            'outreach_id': f'O{len(outreach_rows)+1:07d}',
            'member_id': mid,
            'outreach_date': pd.to_datetime('2025-03-01') + pd.to_timedelta(np.random.randint(0,240), unit='D'),
            'channel': np.random.choice(['Phone','SMS','Email','Care Manager'], p=[.35,.30,.25,.10]),
            'outcome': np.random.choice(['Reached','Left Message','No Response','Opted Out'], p=[.46,.22,.27,.05])
        })
outreach = pd.DataFrame(outreach_rows)
outreach.to_csv(RAW / 'outreach.csv', index=False)

# Processed summary: PDC approximated as capped total days supply / 365
pdc = med_fills.groupby('member_id')['days_supply'].sum().reset_index(name='total_days_supply')
pdc['pdc_rate'] = np.round(np.minimum(pdc['total_days_supply'] / 365, 1.0), 3)
pdc['adherence_status'] = np.where(pdc['pdc_rate'] >= .80, 'Adherent', 'Non-Adherent')
claim_summary = claims.groupby('member_id').agg(total_claim_cost=('allowed_amount','sum'), er_visits=('service_type', lambda x: (x=='Emergency').sum()), inpatient_visits=('service_type', lambda x: (x=='Inpatient').sum())).reset_index()
out_summary = outreach.groupby('member_id').agg(outreach_count=('outreach_id','count'), successful_contacts=('outcome', lambda x: (x=='Reached').sum())).reset_index()
summary = members.merge(pdc, on='member_id', how='left').merge(claim_summary, on='member_id', how='left').merge(out_summary, on='member_id', how='left')
summary[['total_claim_cost','er_visits','inpatient_visits','outreach_count','successful_contacts']] = summary[['total_claim_cost','er_visits','inpatient_visits','outreach_count','successful_contacts']].fillna(0)
summary['pdc_rate'] = summary['pdc_rate'].fillna(0)
summary['adherence_status'] = np.where(summary['pdc_rate'] >= .80, 'Adherent', 'Non-Adherent')
summary.to_csv(PROCESSED / 'member_adherence_summary.csv', index=False)
print('Synthetic healthcare data generated successfully.')
