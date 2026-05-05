# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python top_ups_initiate_initiate_topup_with_credits.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.top_ups.initiate(
        body={
            "amount": 50,
            "credit_expires_at": "2024-07-29T15:51:28.071Z",
            "currency": "USD",
            "customer_id": "cust_473cr1y0ghbyc3m1yfbwvn3nxx",
            "description": "Image generation credits",
            "destination": {"account_name": "default", "asset": "USD", "exchange_rate": 1000000},
            "failure_url": "https://glitch.ai/callbacks/credyt-failure",
            "metadata": {"order_id": "order_12345"},
            "return_url": "https://glitch.ai/account",
        },
    )
    print(response)


# x-ms-original-file: next/TopUps_initiate_Initiate_Top-up_with_Credits.json
if __name__ == "__main__":
    main()
