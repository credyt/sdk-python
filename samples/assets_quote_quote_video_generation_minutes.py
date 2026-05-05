# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python assets_quote_quote_video_generation_minutes.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.assets.quote(
        asset_code="VIDGENMIN",
        body={"amount": 10, "source": "USD"},
    )
    print(response)


# x-ms-original-file: next/Assets_quote_Quote_Video_Generation_Minutes.json
if __name__ == "__main__":
    main()
