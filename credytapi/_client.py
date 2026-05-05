# coding=utf-8

from copy import deepcopy
from typing import Any
from typing_extensions import Self

from corehttp.credentials import ServiceKeyCredential
from corehttp.rest import HttpRequest, HttpResponse
from corehttp.runtime import PipelineClient, policies

from ._configuration import CredytApiClientConfiguration
from ._utils.serialization import Deserializer, Serializer
from .billingportal.operations import BillingPortalOperations
from .operations import (
    AccountsOperations,
    AssetsOperations,
    CustomersOperations,
    EventsOperations,
    ProductsOperations,
    TopUpsOperations,
)
from .vendors.operations import VendorsOperations
from .wallets.operations import WalletsOperations
from .webhooks.operations import WebhooksOperations


class CredytApiClient:  # pylint: disable=client-accepts-api-version-keyword,too-many-instance-attributes
    """CredytApiClient.

    :ivar wallets: WalletsOperations operations
    :vartype wallets: credytapi.operations.WalletsOperations
    :ivar billing_portal: BillingPortalOperations operations
    :vartype billing_portal: credytapi.operations.BillingPortalOperations
    :ivar vendors: VendorsOperations operations
    :vartype vendors: credytapi.operations.VendorsOperations
    :ivar webhooks: WebhooksOperations operations
    :vartype webhooks: credytapi.operations.WebhooksOperations
    :ivar assets: AssetsOperations operations
    :vartype assets: credytapi.operations.AssetsOperations
    :ivar products: ProductsOperations operations
    :vartype products: credytapi.operations.ProductsOperations
    :ivar customers: CustomersOperations operations
    :vartype customers: credytapi.operations.CustomersOperations
    :ivar top_ups: TopUpsOperations operations
    :vartype top_ups: credytapi.operations.TopUpsOperations
    :ivar events: EventsOperations operations
    :vartype events: credytapi.operations.EventsOperations
    :ivar accounts: AccountsOperations operations
    :vartype accounts: credytapi.operations.AccountsOperations
    :param credential: Credential used to authenticate requests to the service. Required.
    :type credential: ~corehttp.credentials.ServiceKeyCredential
    :keyword endpoint: Service host. Default value is "https://api.credyt.ai".
    :paramtype endpoint: str
    """

    def __init__(
        self, credential: ServiceKeyCredential, *, endpoint: str = "https://api.credyt.ai", **kwargs: Any
    ) -> None:
        _endpoint = "{endpoint}"
        self._config = CredytApiClientConfiguration(credential=credential, endpoint=endpoint, **kwargs)

        _policies = kwargs.pop("policies", None)
        if _policies is None:
            _policies = [
                self._config.headers_policy,
                self._config.user_agent_policy,
                self._config.proxy_policy,
                policies.ContentDecodePolicy(**kwargs),
                self._config.retry_policy,
                self._config.authentication_policy,
                self._config.logging_policy,
            ]
        self._client: PipelineClient = PipelineClient(endpoint=_endpoint, policies=_policies, **kwargs)

        self._serialize = Serializer()
        self._deserialize = Deserializer()
        self._serialize.client_side_validation = False
        self.wallets = WalletsOperations(self._client, self._config, self._serialize, self._deserialize)
        self.billing_portal = BillingPortalOperations(self._client, self._config, self._serialize, self._deserialize)
        self.vendors = VendorsOperations(self._client, self._config, self._serialize, self._deserialize)
        self.webhooks = WebhooksOperations(self._client, self._config, self._serialize, self._deserialize)
        self.assets = AssetsOperations(self._client, self._config, self._serialize, self._deserialize)
        self.products = ProductsOperations(self._client, self._config, self._serialize, self._deserialize)
        self.customers = CustomersOperations(self._client, self._config, self._serialize, self._deserialize)
        self.top_ups = TopUpsOperations(self._client, self._config, self._serialize, self._deserialize)
        self.events = EventsOperations(self._client, self._config, self._serialize, self._deserialize)
        self.accounts = AccountsOperations(self._client, self._config, self._serialize, self._deserialize)

    def send_request(self, request: HttpRequest, *, stream: bool = False, **kwargs: Any) -> HttpResponse:
        """Runs the network request through the client's chained policies.

        >>> from corehttp.rest import HttpRequest
        >>> request = HttpRequest("GET", "https://www.example.org/")
        <HttpRequest [GET], url: 'https://www.example.org/'>
        >>> response = client.send_request(request)
        <HttpResponse: 200 OK>

        For more information on this code flow, see https://aka.ms/azsdk/dpcodegen/python/send_request

        :param request: The network request you want to make. Required.
        :type request: ~corehttp.rest.HttpRequest
        :keyword bool stream: Whether the response payload will be streamed. Defaults to False.
        :return: The response of your network call. Does not do error handling on your response.
        :rtype: ~corehttp.rest.HttpResponse
        """

        request_copy = deepcopy(request)
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }

        request_copy.url = self._client.format_url(request_copy.url, **path_format_arguments)
        return self._client.send_request(request_copy, stream=stream, **kwargs)  # type: ignore

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> Self:
        self._client.__enter__()
        return self

    def __exit__(self, *exc_details: Any) -> None:
        self._client.__exit__(*exc_details)
