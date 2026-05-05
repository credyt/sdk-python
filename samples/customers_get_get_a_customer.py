# coding=utf-8

import os

from corehttp.credentials import ServiceKeyCredential

from credytapi import CredytApiClient

"""
# PREREQUISITES
    pip install credyt-api
# USAGE
    python customers_get_get_a_customer.py

    Before run the sample, please set environment variables AZURE_KEY with real value
    which can access your service
"""


def main():
    client = CredytApiClient(
        credential=ServiceKeyCredential(key=os.getenv("CREDYT_API_KEY")),
    )

    response = client.customers.get(
        customer_id="cust_4qh0wajx2n9qtazh2tghzkyan2",
    )
    print(response)


# x-ms-original-file: next/Customers_get_Get_a_Customer.json
if __name__ == "__main__":
    main()
