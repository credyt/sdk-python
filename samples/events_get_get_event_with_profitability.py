# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python events_get_get_event_with_profitability.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.events.get(
        event_id="9c2c8e3a-7f6b-4f5e-9c1f-2e6b6a4a9f21",
    )
    print(response)


# x-ms-original-file: next/Events_get_Get_Event_with_Profitability.json
if __name__ == "__main__":
    main()
