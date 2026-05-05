# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python assets_get_get_a_video_generation_minutes_asset.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.assets.get(
        asset_code="VIDGENMIN",
    )
    print(response)


# x-ms-original-file: next/Assets_get_Get_a_Video_Generation_Minutes_Asset.json
if __name__ == "__main__":
    main()
