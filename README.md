# Python SDK for Credyt.ai API

## Getting started

### Prequisites

- Python 3.9 or later is required to use this package.

### Install the package

Step into folder where setup.py is then run:

```bash
pip install credyt/api-client
```

### Examples

```python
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
```

For more examples, check the [samples](samples/) folder.