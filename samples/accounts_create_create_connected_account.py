# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python accounts_create_create_connected_account.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.accounts.create(
        body={"external_id": "4bc6fbfc5493", "name": "BingoLingo"},
    )
    print(response)


# x-ms-original-file: next/Accounts_create_Create_Connected_Account.json
if __name__ == "__main__":
    main()
