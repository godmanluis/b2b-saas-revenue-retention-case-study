import os
import random
from datetime import date, timedelta
import csv
import json

random.seed(42)
os.makedirs("data", exist_ok=True)

PLANS = [
    {"plan": "Starter", "mrr": 99},
    {"plan": "Growth", "mrr": 299},
    {"plan": "Enterprise", "mrr": 999},
]
REGIONS = ["North America", "Europe", "LATAM", "APAC"]

customers = []
subscriptions = []
sub_id = 1000

for cust_id in range(1, 201):
    signup_offset = random.randint(0, 540)
    signup_date = date(2025, 1, 1) + timedelta(days=signup_offset)
    region = random.choice(REGIONS)
    customers.append([cust_id, f"Account_{cust_id:03d}", region, signup_date.isoformat()])

    current_plan_idx = random.choices([0, 1, 2], weights=[0.5, 0.35, 0.15])[0]
    current_date = signup_date
    end_horizon = date(2026, 12, 1)

    while current_date < end_horizon:
        next_month = (current_date.replace(day=28) + timedelta(days=4)).replace(day=1)
        plan_info = PLANS[current_plan_idx]
        status = "Active"

        roll = random.random()
        if roll < 0.05:
            status = "Churned"
            subscriptions.append([sub_id, cust_id, current_date.isoformat(), plan_info["plan"], 0, status])
            sub_id += 1
            break
        elif roll < 0.13 and current_plan_idx < 2:
            current_plan_idx += 1
            plan_info = PLANS[current_plan_idx]
            status = "Upgraded"

        subscriptions.append([sub_id, cust_id, current_date.isoformat(), plan_info["plan"], plan_info["mrr"], status])
        sub_id += 1
        current_date = next_month

with open("data/dim_customers.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["customer_id", "account_name", "region", "signup_date"])
    writer.writerows(customers)

with open("data/fact_subscriptions.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["subscription_id", "customer_id", "billing_month", "plan_tier", "mrr_usd", "status"])
    writer.writerows(subscriptions)

dashboard_data = {
    "customers": [
        {
            "customer_id": customer[0],
            "account_name": customer[1],
            "region": customer[2],
            "signup_date": customer[3],
        }
        for customer in customers
    ],
    "subscriptions": [
        {
            "subscription_id": subscription[0],
            "customer_id": subscription[1],
            "billing_month": subscription[2],
            "plan_tier": subscription[3],
            "mrr_usd": subscription[4],
            "status": subscription[5],
        }
        for subscription in subscriptions
    ],
}
with open("data/dashboard_data.json", "w", encoding="utf-8") as f:
    json.dump(dashboard_data, f, separators=(",", ":"))

print(
    f"Generated {len(customers)} accounts and {len(subscriptions)} monthly "
    "billing records in /data."
)
