# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python events_send_usage_video_generated_with_costs.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    client.events.send_usage(
        body={
            "customer_id": "cust_4zrjbt38gmpb55h95ygp38sp40",
            "events": [
                {
                    "costs": [
                        {
                            "amount": 0.16,
                            "currency": "USD",
                            "description": "OpenAI Sora",
                            "id": "68116730-e125-408b-8f75-90f1fb9aa7dd",
                            "metadata": {"billing_type": "per_minute", "model": "sora-fast", "resolution": "1080p"},
                            "vendor_id": "vnd_4rcmsv3fagtvha1j05q4fymsmw",
                        }
                    ],
                    "data": {"minutes": 2, "model": "video fast", "speed": "fast"},
                    "description": "Video gen completed",
                    "event_type": "video_generated",
                    "id": "9c2c8e3a-7f6b-4f5e-9c1f-2e6b6a4a9f21",
                    "occurred_at": "2026-01-05T14:32:18Z",
                    "subject": "chat_videoId39854734",
                }
            ],
        },
    )


# x-ms-original-file: next/Events_send_usage_Video_Generated_with_Costs.json
if __name__ == "__main__":
    main()
