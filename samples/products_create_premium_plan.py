# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python products_create_premium_plan.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.products.create(
        body={
            "code": "premium_monthly_01",
            "entitlements": [
                {
                    "accounting": {"cost_basis": "auto", "revenue_basis": 0},
                    "amount": 1000,
                    "asset": "CREDIT",
                    "lifecycle": {"duration": "month", "refresh": {"strategy": "expire_and_replace"}},
                    "name": "Monthly Credit Allowance",
                    "purpose": "bundled",
                }
            ],
            "name": "Premium Plan",
            "prices": [
                {
                    "billing_model": {"recurring": {"interval": "month"}, "type": "recurring"},
                    "name": "Monthly Subscription Fee",
                    "pricing": [{"asset": "USD", "values": [{"unit_price": 20}]}],
                    "type": "fixed",
                },
                {
                    "billing_model": {"type": "real_time"},
                    "name": "Image Generation",
                    "pricing": [{"asset": "CREDIT", "values": [{"unit_price": 10}]}],
                    "type": "usage_based",
                    "usage_calculation": {"event_type": "image_generated", "usage_type": "unit"},
                },
            ],
            "publish": True,
        },
    )
    print(response)


# x-ms-original-file: next/Products_create_Premium_Plan.json
if __name__ == "__main__":
    main()
