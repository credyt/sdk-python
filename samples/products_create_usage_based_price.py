# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python products_create_usage_based_price.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.products.create(
        body={
            "code": "glitch_video_std",
            "name": "Glitch Video",
            "prices": [
                {
                    "billing_model": {"type": "real_time"},
                    "name": "Video Promotion",
                    "pricing": [{"asset": "USD", "values": [{"unit_price": 0.5}]}],
                    "type": "usage_based",
                    "usage_calculation": {
                        "event_type": "video_promoted",
                        "source_reference_field": "video_id",
                        "usage_type": "unit",
                    },
                }
            ],
            "publish": True,
        },
    )
    print(response)


# x-ms-original-file: next/Products_create_Usage_Based_Price.json
if __name__ == "__main__":
    main()
