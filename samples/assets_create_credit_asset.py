# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python assets_create_credit_asset.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.assets.create(
        body={
            "code": "CREDIT",
            "label": "CR",
            "name": "Credits",
            "precision": 0,
            "rates": [{"rate": 0.05, "source": "USD"}],
            "symbol": "⭐",
        },
    )
    print(response)


# x-ms-original-file: next/Assets_create_CREDIT_Asset.json
if __name__ == "__main__":
    main()
