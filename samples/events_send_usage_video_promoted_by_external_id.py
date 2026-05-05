# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python events_send_usage_video_promoted_by_external_id.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    client.events.send_usage(
        body={
            "customer_external_id": "<your customer ID or reference>",
            "events": [
                {
                    "data": {"promo_id": "pro_4tbftjwzxja1h71nzas1g0g1xm"},
                    "description": "Video Promoted",
                    "event_type": "video_promoted",
                    "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
                    "occurred_at": "2025-10-17T21:21:27.024729Z",
                    "subject": "video_5f53d23a4958",
                }
            ],
        },
    )


# x-ms-original-file: next/Events_send_usage_Video_Promoted_by_External_ID.json
if __name__ == "__main__":
    main()
