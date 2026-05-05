# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python billing_portal_create_portal_session_start_a_session.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.billing_portal.create_portal_session(
        body={
            "customer_id": "{{customerId}}",
            "failure_url": "https://glitch.ai/callbacks/credyt/failure",
            "return_url": "https://glitch.ai/account",
        },
    )
    print(response)


# x-ms-original-file: next/BillingPortal_createPortalSession_Start_a_Session.json
if __name__ == "__main__":
    main()
