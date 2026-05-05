# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python customers_create_subscribe_to_premium_plan.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.customers.create(
        body={
            "email": "j.doe@gmail.com",
            "external_id": "18991",
            "name": "John Doe",
            "subscriptions": [
                {
                    "failure_url": "https://glitch.ai/callbacks/credyt/failure",
                    "products": [{"code": "premium_monthly_01"}],
                    "redirect_to": "portal",
                    "return_url": "https://glitch.ai/account",
                }
            ],
        },
    )
    print(response)


# x-ms-original-file: next/Customers_create_Subscribe_to_Premium_Plan.json
if __name__ == "__main__":
    main()
