# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python events_send_usage_video_generated.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    client.events.send_usage(
        body={
            "customer_id": "cust_4td6grpw680sgewcaz5p89pf40",
            "events": [
                {
                    "data": {"minutes": 10, "speed": "fast"},
                    "description": "Video Generated",
                    "event_type": "video_generated",
                    "id": "ba15987a-7b68-4a9d-b2e6-eadeff29e657",
                    "occurred_at": "2025-11-04T21:53:21.392Z",
                    "subject": "video_defc8524",
                }
            ],
        },
    )


# x-ms-original-file: next/Events_send_usage_Video_Generated.json
if __name__ == "__main__":
    main()
