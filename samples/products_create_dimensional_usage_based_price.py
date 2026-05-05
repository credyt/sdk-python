# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python products_create_dimensional_usage_based_price.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.products.create(
        body={
            "code": "glitch_video_adv",
            "name": "Glitch Video Advanced",
            "prices": [
                {
                    "billing_model": {"type": "real_time"},
                    "name": "Video Generation Compute",
                    "pricing": [
                        {
                            "asset": "USD",
                            "values": [
                                {
                                    "dimensions": {"speed": "fast"},
                                    "name": "Video Generation Minutes (Fast)",
                                    "values": [{"volume_rate": 1}],
                                },
                                {
                                    "dimensions": {"speed": "regular"},
                                    "name": "Video Generation Minutes (Regular)",
                                    "values": [{"volume_rate": 0.4}],
                                },
                            ],
                        }
                    ],
                    "type": "usage_based",
                    "usage_calculation": {
                        "billable_dimensions": ["speed"],
                        "event_type": "video_generated",
                        "source_reference_field": "video_id",
                        "usage_type": "unit_and_volume",
                        "volume_field": "minutes",
                    },
                }
            ],
            "publish": True,
        },
    )
    print(response)


# x-ms-original-file: next/Products_create_Dimensional_Usage_Based_Price.json
if __name__ == "__main__":
    main()
