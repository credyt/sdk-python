# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python customers_create_customer_created_with_pending_subscription.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.customers.create(
        body={
            "name": "str",
            "email": "str",
            "external_accounts": [{"provider": "str", "provider_id": "str"}],
            "external_id": "str",
            "metadata": {"str": "str"},
            "subscriptions": [
                {
                    "products": [{"code": "str", "id": "str", "version": 0}],
                    "failure_url": "str",
                    "redirect_to": "str",
                    "renews_at": "2020-02-20 00:00:00",
                    "return_url": "str",
                    "starts_at": "2020-02-20 00:00:00",
                }
            ],
        },
    )
    print(response)


# x-ms-original-file: next/Customers_create_Customer_Created_with_Pending_Subscription.json
if __name__ == "__main__":
    main()
