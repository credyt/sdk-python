# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python products_create_glitch_video_vidgenmin.py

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
                    "name": "Video Generation",
                    "pricing": [{"asset": "VIDGENMIN", "values": [{"volume_rate": 1}]}],
                    "type": "usage_based",
                    "usage_calculation": {
                        "event_type": "video_generated",
                        "usage_type": "volume",
                        "volume_field": "minutes",
                    },
                }
            ],
            "publish": True,
        },
    )
    print(response)


# x-ms-original-file: next/Products_create_Glitch_Video_VIDGENMIN.json
if __name__ == "__main__":
    main()
