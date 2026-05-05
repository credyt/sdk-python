# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python products_create_monthly_fixed_fee.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.products.create(
        body={
            "code": "glitch_pro",
            "name": "Glitch Pro Subscription",
            "prices": [
                {
                    "billing_model": {"recurring": {"interval": "month"}, "type": "recurring"},
                    "id": "prc_4asvwjbgbypk6d9z3xp95ttrc8",
                    "name": "Monthly Subscription",
                    "pricing": [{"asset": "USD", "values": [{"unit_price": 20}]}],
                    "type": "fixed",
                }
            ],
            "publish": True,
        },
    )
    print(response)


# x-ms-original-file: next/Products_create_Monthly_Fixed_Fee.json
if __name__ == "__main__":
    main()
