# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python customers_create_create_a_customer.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.customers.create(
        body={
            "external_id": "18991",
            "name": "Walter Kreiger",
            "subscriptions": [{"products": [{"code": "glitch_video_std", "version": "default"}]}],
        },
    )
    print(response)


# x-ms-original-file: next/Customers_create_Create_a_Customer.json
if __name__ == "__main__":
    main()
