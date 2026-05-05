# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python customers_create_subscribe_to_glitch_video.py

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
            "name": "John Doe",
            "subscriptions": [{"products": [{"code": "glitch_video_std"}]}],
        },
    )
    print(response)


# x-ms-original-file: next/Customers_create_Subscribe_to_Glitch_Video.json
if __name__ == "__main__":
    main()
