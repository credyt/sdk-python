# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python products_create_free_tier.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.products.create(
        body={
            "code": "free_tier_01",
            "entitlements": [
                {
                    "accounting": {"cost_basis": "auto", "revenue_basis": 0},
                    "amount": 50,
                    "asset": "CREDIT",
                    "lifecycle": {"duration": "day", "refresh": {"strategy": "expire_and_replace"}},
                    "name": "Daily Reward",
                    "purpose": "promotion",
                }
            ],
            "name": "Free Tier Product",
            "prices": [
                {
                    "billing_model": {"type": "real_time"},
                    "name": "Image Generation",
                    "pricing": [{"asset": "CREDIT", "values": [{"unit_price": 5}]}],
                    "type": "usage_based",
                    "usage_calculation": {"event_type": "image_generated", "usage_type": "unit"},
                }
            ],
            "publish": True,
        },
    )
    print(response)


# x-ms-original-file: next/Products_create_Free_Tier.json
if __name__ == "__main__":
    main()
