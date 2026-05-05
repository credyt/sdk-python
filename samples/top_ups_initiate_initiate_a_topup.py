# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python top_ups_initiate_initiate_a_topup.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.top_ups.initiate(
        body={
            "amount": 25,
            "currency": "USD",
            "customer_id": "cust_473cr1y0ghbyc3m1yfbwvn3nxx",
            "description": "Video Promotion Credits",
            "failure_url": "https://glitch.ai/callbacks/credyt-failure",
            "return_url": "https://glitch.ai/account",
        },
    )
    print(response)


# x-ms-original-file: next/TopUps_initiate_Initiate_a_Top-up.json
if __name__ == "__main__":
    main()
