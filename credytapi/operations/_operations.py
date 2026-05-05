# pylint: disable=too-many-lines
# coding=utf-8
from collections.abc import MutableMapping
import datetime
from io import IOBase
import json
from typing import Any, Callable, IO, Optional, TypeVar, Union, overload

from corehttp.exceptions import (
    ClientAuthenticationError,
    HttpResponseError,
    ResourceExistsError,
    ResourceNotFoundError,
    ResourceNotModifiedError,
    StreamClosedError,
    StreamConsumedError,
    map_error,
)
from corehttp.rest import HttpRequest, HttpResponse
from corehttp.runtime import PipelineClient
from corehttp.runtime.pipeline import PipelineResponse
from corehttp.utils import case_insensitive_dict

from .. import models as _models1
from ...credyt.shared import models as _credyt_shared_models4
from .._configuration import CredytApiClientConfiguration
from .._utils.model_base import SdkJSONEncoder, _deserialize, _failsafe_deserialize
from .._utils.serialization import Deserializer, Serializer
from ..productcatalog import models as _productcatalog_models2

JSON = MutableMapping[str, Any]
T = TypeVar("T")
ClsType = Optional[Callable[[PipelineResponse[HttpRequest, HttpResponse], T, dict[str, Any]], Any]]
List = list

_SERIALIZER = Serializer()
_SERIALIZER.client_side_validation = False


def build_assets_create_request(**kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/assets"

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_assets_list_request(
    *, offset: Optional[int] = None, limit: Optional[int] = None, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
    _params = case_insensitive_dict(kwargs.pop("params", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/assets"

    # Construct parameters
    if offset is not None:
        _params["offset"] = _SERIALIZER.query("offset", offset, "int")
    if limit is not None:
        _params["limit"] = _SERIALIZER.query("limit", limit, "int")

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, params=_params, headers=_headers, **kwargs)


def build_assets_get_request(asset_code: str, **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/assets/{assetCode}"
    path_format_arguments = {
        "assetCode": _SERIALIZER.url("asset_code", asset_code, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


def build_assets_add_rate_request(asset_code: str, **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    # Construct URL
    _url = "/assets/{assetCode}/rates"
    path_format_arguments = {
        "assetCode": _SERIALIZER.url("asset_code", asset_code, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_assets_quote_request(asset_code: str, **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/assets/{assetCode}/quote"
    path_format_arguments = {
        "assetCode": _SERIALIZER.url("asset_code", asset_code, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_products_create_request(**kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/products"

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_products_get_request(product_id: str, **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/products/{productId}"
    path_format_arguments = {
        "productId": _SERIALIZER.url("product_id", product_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


def build_products_list_request(
    *, offset: Optional[int] = None, limit: Optional[int] = None, code: Optional[str] = None, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
    _params = case_insensitive_dict(kwargs.pop("params", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/products"

    # Construct parameters
    if offset is not None:
        _params["offset"] = _SERIALIZER.query("offset", offset, "int")
    if limit is not None:
        _params["limit"] = _SERIALIZER.query("limit", limit, "int")
    if code is not None:
        _params["code"] = _SERIALIZER.query("code", code, "str")

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, params=_params, headers=_headers, **kwargs)


def build_products_delete_request(product_id: str, **kwargs: Any) -> HttpRequest:
    # Construct URL
    _url = "/products/{productId}"
    path_format_arguments = {
        "productId": _SERIALIZER.url("product_id", product_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    return HttpRequest(method="DELETE", url=_url, **kwargs)


def build_products_create_version_request(product_id: str, **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/products/{productId}"
    path_format_arguments = {
        "productId": _SERIALIZER.url("product_id", product_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_products_get_version_request(product_id: str, version: Union[int, str], **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/products/{productId}/{version}"
    path_format_arguments = {
        "productId": _SERIALIZER.url("product_id", product_id, "str"),
        "version": _SERIALIZER.url("version", version, "int"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


def build_products_update_version_request(product_id: str, version: Union[int, str], **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    # Construct URL
    _url = "/products/{productId}/{version}"
    path_format_arguments = {
        "productId": _SERIALIZER.url("product_id", product_id, "str"),
        "version": _SERIALIZER.url("version", version, "int"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")

    return HttpRequest(method="PATCH", url=_url, headers=_headers, **kwargs)


def build_products_archive_version_request(product_id: str, version: Union[int, str], **kwargs: Any) -> HttpRequest:
    # Construct URL
    _url = "/products/{productId}/{version}"
    path_format_arguments = {
        "productId": _SERIALIZER.url("product_id", product_id, "str"),
        "version": _SERIALIZER.url("version", version, "int"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    return HttpRequest(method="DELETE", url=_url, **kwargs)


def build_products_simulate_usage_request(product_id: str, version: Union[int, str], **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/products/{productId}/{version}/simulate-usage"
    path_format_arguments = {
        "productId": _SERIALIZER.url("product_id", product_id, "str"),
        "version": _SERIALIZER.url("version", version, "int"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_products_get_subscribers_request(
    product_id: str, *, offset: Optional[int] = None, limit: Optional[int] = None, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
    _params = case_insensitive_dict(kwargs.pop("params", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/products/{productId}/subscribers"
    path_format_arguments = {
        "productId": _SERIALIZER.url("product_id", product_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct parameters
    if offset is not None:
        _params["offset"] = _SERIALIZER.query("offset", offset, "int")
    if limit is not None:
        _params["limit"] = _SERIALIZER.query("limit", limit, "int")

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, params=_params, headers=_headers, **kwargs)


def build_customers_create_request(**kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/customers"

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_customers_list_request(
    *,
    offset: Optional[int] = None,
    limit: Optional[int] = None,
    customer_id: Optional[str] = None,
    external_id: Optional[str] = None,
    email: Optional[str] = None,
    name: Optional[str] = None,
    status: Optional[Union[str, _models1.CustomerSubscriptionStatus]] = None,
    **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
    _params = case_insensitive_dict(kwargs.pop("params", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/customers"

    # Construct parameters
    if offset is not None:
        _params["offset"] = _SERIALIZER.query("offset", offset, "int")
    if limit is not None:
        _params["limit"] = _SERIALIZER.query("limit", limit, "int")
    if customer_id is not None:
        _params["customer_id"] = _SERIALIZER.query("customer_id", customer_id, "str")
    if external_id is not None:
        _params["external_id"] = _SERIALIZER.query("external_id", external_id, "str")
    if email is not None:
        _params["email"] = _SERIALIZER.query("email", email, "str")
    if name is not None:
        _params["name"] = _SERIALIZER.query("name", name, "str")
    if status is not None:
        _params["status"] = _SERIALIZER.query("status", status, "str")

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, params=_params, headers=_headers, **kwargs)


def build_customers_get_request(customer_id: str, **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/customers/{customerId}"
    path_format_arguments = {
        "customerId": _SERIALIZER.url("customer_id", customer_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


def build_customers_update_request(customer_id: str, **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    # Construct URL
    _url = "/customers/{customerId}"
    path_format_arguments = {
        "customerId": _SERIALIZER.url("customer_id", customer_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")

    return HttpRequest(method="PATCH", url=_url, headers=_headers, **kwargs)


def build_customers_create_subscription_request(  # pylint: disable=name-too-long
    customer_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/customers/{customerId}/subscriptions"
    path_format_arguments = {
        "customerId": _SERIALIZER.url("customer_id", customer_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_customers_update_subscription_request(  # pylint: disable=name-too-long
    customer_id: str, subscription_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    # Construct URL
    _url = "/customers/{customerId}/subscriptions/{subscriptionId}"
    path_format_arguments = {
        "customerId": _SERIALIZER.url("customer_id", customer_id, "str"),
        "subscriptionId": _SERIALIZER.url("subscription_id", subscription_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")

    return HttpRequest(method="PATCH", url=_url, headers=_headers, **kwargs)


def build_customers_update_subscription_product_request(  # pylint: disable=name-too-long
    customer_id: str, subscription_id: str, product_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    # Construct URL
    _url = "/customers/{customerId}/subscriptions/{subscriptionId}/products/{productId}"
    path_format_arguments = {
        "customerId": _SERIALIZER.url("customer_id", customer_id, "str"),
        "subscriptionId": _SERIALIZER.url("subscription_id", subscription_id, "str"),
        "productId": _SERIALIZER.url("product_id", product_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")

    return HttpRequest(method="PATCH", url=_url, headers=_headers, **kwargs)


def build_top_ups_initiate_request(**kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/top-ups"

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_top_ups_get_request(top_up_id: str, **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/top-ups/{topUpId}"
    path_format_arguments = {
        "topUpId": _SERIALIZER.url("top_up_id", top_up_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


def build_events_send_usage_request(**kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    # Construct URL
    _url = "/events"

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_events_list_request(
    *,
    offset: Optional[int] = None,
    limit: Optional[int] = None,
    event_id: Optional[str] = None,
    customer_id: Optional[str] = None,
    customer_external_id: Optional[str] = None,
    subject: Optional[str] = None,
    period_from: Optional[datetime.date] = None,
    period_to: Optional[datetime.date] = None,
    event_types: Optional[str] = None,
    has_fees: Optional[bool] = None,
    **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
    _params = case_insensitive_dict(kwargs.pop("params", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/events"

    # Construct parameters
    if offset is not None:
        _params["offset"] = _SERIALIZER.query("offset", offset, "int")
    if limit is not None:
        _params["limit"] = _SERIALIZER.query("limit", limit, "int")
    if event_id is not None:
        _params["event_id"] = _SERIALIZER.query("event_id", event_id, "str")
    if customer_id is not None:
        _params["customer_id"] = _SERIALIZER.query("customer_id", customer_id, "str")
    if customer_external_id is not None:
        _params["customer_external_id"] = _SERIALIZER.query("customer_external_id", customer_external_id, "str")
    if subject is not None:
        _params["subject"] = _SERIALIZER.query("subject", subject, "str")
    if period_from is not None:
        _params["period_from"] = _SERIALIZER.query("period_from", period_from, "date")
    if period_to is not None:
        _params["period_to"] = _SERIALIZER.query("period_to", period_to, "date")
    if event_types is not None:
        _params["event_types"] = _SERIALIZER.query("event_types", event_types, "str")
    if has_fees is not None:
        _params["has_fees"] = _SERIALIZER.query("has_fees", has_fees, "bool")

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, params=_params, headers=_headers, **kwargs)


def build_events_get_request(event_id: str, **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/events/{eventId}"
    path_format_arguments = {
        "eventId": _SERIALIZER.url("event_id", event_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


def build_accounts_create_request(**kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/accounts"

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_accounts_list_request(
    *, offset: Optional[int] = None, limit: Optional[int] = None, external_id: Optional[str] = None, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
    _params = case_insensitive_dict(kwargs.pop("params", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/accounts"

    # Construct parameters
    if offset is not None:
        _params["offset"] = _SERIALIZER.query("offset", offset, "int")
    if limit is not None:
        _params["limit"] = _SERIALIZER.query("limit", limit, "int")
    if external_id is not None:
        _params["external_id"] = _SERIALIZER.query("external_id", external_id, "str")

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, params=_params, headers=_headers, **kwargs)


def build_accounts_get_request(account_id: str, **kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/accounts/{accountId}"
    path_format_arguments = {
        "accountId": _SERIALIZER.url("account_id", account_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


def build_accounts_get_context_request(**kwargs: Any) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/accounts/self"

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


class AssetsOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`assets` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

    @overload
    def create(
        self, body: _models1.CreateAssetRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateAssetResponse:
        """Create an asset.

        Create a new custom asset.

        :param body: Required.
        :type body: ~credytapi.models.CreateAssetRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateAssetResponse. The CreateAssetResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateAssetResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create(
        self, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateAssetResponse:
        """Create an asset.

        Create a new custom asset.

        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateAssetResponse. The CreateAssetResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateAssetResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create(
        self, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateAssetResponse:
        """Create an asset.

        Create a new custom asset.

        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateAssetResponse. The CreateAssetResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateAssetResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create(
        self, body: Union[_models1.CreateAssetRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models1.CreateAssetResponse:
        """Create an asset.

        Create a new custom asset.

        :param body: Is one of the following types: CreateAssetRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.CreateAssetRequest or JSON or IO[bytes]
        :return: CreateAssetResponse. The CreateAssetResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateAssetResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[_models1.CreateAssetResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_assets_create_request(
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [201]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.CreateAssetResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def list(
        self, *, offset: Optional[int] = None, limit: Optional[int] = None, **kwargs: Any
    ) -> _credyt_shared_models4.PageListAssetsItem:
        """List assets.

        Returns a paged list of assets sorted by code alphabetically.

        :keyword offset: The number of items to offset. Default value is None.
        :paramtype offset: int
        :keyword limit: The number of items to return. Default value is None.
        :paramtype limit: int
        :return: PageListAssetsItem. The PageListAssetsItem is compatible with MutableMapping
        :rtype: ~credyt.shared.models.PageListAssetsItem
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_credyt_shared_models4.PageListAssetsItem] = kwargs.pop("cls", None)

        _request = build_assets_list_request(
            offset=offset,
            limit=limit,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_credyt_shared_models4.PageListAssetsItem, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get(self, asset_code: str, **kwargs: Any) -> _models1.GetAssetResponse:
        """Get an asset's details.

        Returns an existing asset.

        :param asset_code: The unique code of the asset. Required.
        :type asset_code: str
        :return: GetAssetResponse. The GetAssetResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.GetAssetResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_models1.GetAssetResponse] = kwargs.pop("cls", None)

        _request = build_assets_get_request(
            asset_code=asset_code,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.GetAssetResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def add_rate(
        self,
        asset_code: str,
        body: _models1.AddAssetRateRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> None:
        """Add a new asset buy rate.

        Adds a new buy rate for an asset.

        :param asset_code: The unique code of the asset. Required.
        :type asset_code: str
        :param body: Required.
        :type body: ~credytapi.models.AddAssetRateRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def add_rate(self, asset_code: str, body: JSON, *, content_type: str = "application/json", **kwargs: Any) -> None:
        """Add a new asset buy rate.

        Adds a new buy rate for an asset.

        :param asset_code: The unique code of the asset. Required.
        :type asset_code: str
        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def add_rate(
        self, asset_code: str, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> None:
        """Add a new asset buy rate.

        Adds a new buy rate for an asset.

        :param asset_code: The unique code of the asset. Required.
        :type asset_code: str
        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def add_rate(  # pylint: disable=inconsistent-return-statements
        self, asset_code: str, body: Union[_models1.AddAssetRateRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> None:
        """Add a new asset buy rate.

        Adds a new buy rate for an asset.

        :param asset_code: The unique code of the asset. Required.
        :type asset_code: str
        :param body: Is one of the following types: AddAssetRateRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.AddAssetRateRequest or JSON or IO[bytes]
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[None] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_assets_add_rate_request(
            asset_code=asset_code,
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _stream = False
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [204]:
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    @overload
    def quote(
        self,
        asset_code: str,
        body: _models1.QuoteAssetRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> _models1.QuoteAssetResponse:
        """Get a quote.

        Helper to get a quote for an asset.

        :param asset_code: The unique code of the asset. Required.
        :type asset_code: str
        :param body: Required.
        :type body: ~credytapi.models.QuoteAssetRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: QuoteAssetResponse. The QuoteAssetResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.QuoteAssetResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def quote(
        self, asset_code: str, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.QuoteAssetResponse:
        """Get a quote.

        Helper to get a quote for an asset.

        :param asset_code: The unique code of the asset. Required.
        :type asset_code: str
        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: QuoteAssetResponse. The QuoteAssetResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.QuoteAssetResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def quote(
        self, asset_code: str, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.QuoteAssetResponse:
        """Get a quote.

        Helper to get a quote for an asset.

        :param asset_code: The unique code of the asset. Required.
        :type asset_code: str
        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: QuoteAssetResponse. The QuoteAssetResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.QuoteAssetResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def quote(
        self, asset_code: str, body: Union[_models1.QuoteAssetRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models1.QuoteAssetResponse:
        """Get a quote.

        Helper to get a quote for an asset.

        :param asset_code: The unique code of the asset. Required.
        :type asset_code: str
        :param body: Is one of the following types: QuoteAssetRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.QuoteAssetRequest or JSON or IO[bytes]
        :return: QuoteAssetResponse. The QuoteAssetResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.QuoteAssetResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[_models1.QuoteAssetResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_assets_quote_request(
            asset_code=asset_code,
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.QuoteAssetResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore


class ProductsOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`products` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

    @overload
    def create(
        self,
        body: _productcatalog_models2.CreateProductRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> _productcatalog_models2.CreateProductResponse:
        """Create a product.

        Creates a new product.

        :param body: Required.
        :type body: ~credytapi.productcatalog.models.CreateProductRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateProductResponse. The CreateProductResponse is compatible with MutableMapping
        :rtype: ~credytapi.productcatalog.models.CreateProductResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create(
        self, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _productcatalog_models2.CreateProductResponse:
        """Create a product.

        Creates a new product.

        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateProductResponse. The CreateProductResponse is compatible with MutableMapping
        :rtype: ~credytapi.productcatalog.models.CreateProductResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create(
        self, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _productcatalog_models2.CreateProductResponse:
        """Create a product.

        Creates a new product.

        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateProductResponse. The CreateProductResponse is compatible with MutableMapping
        :rtype: ~credytapi.productcatalog.models.CreateProductResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create(
        self, body: Union[_productcatalog_models2.CreateProductRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _productcatalog_models2.CreateProductResponse:
        """Create a product.

        Creates a new product.

        :param body: Is one of the following types: CreateProductRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.productcatalog.models.CreateProductRequest or JSON or IO[bytes]
        :return: CreateProductResponse. The CreateProductResponse is compatible with MutableMapping
        :rtype: ~credytapi.productcatalog.models.CreateProductResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[_productcatalog_models2.CreateProductResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_products_create_request(
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [201]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_productcatalog_models2.CreateProductResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get(self, product_id: str, **kwargs: Any) -> _productcatalog_models2.GetProductResponse:
        """Get a product's details.

        Gets the details of an existing product and its versions.

        :param product_id: The ID of the product to retrieve. Required.
        :type product_id: str
        :return: GetProductResponse. The GetProductResponse is compatible with MutableMapping
        :rtype: ~credytapi.productcatalog.models.GetProductResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_productcatalog_models2.GetProductResponse] = kwargs.pop("cls", None)

        _request = build_products_get_request(
            product_id=product_id,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_productcatalog_models2.GetProductResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def list(
        self, *, offset: Optional[int] = None, limit: Optional[int] = None, code: Optional[str] = None, **kwargs: Any
    ) -> _credyt_shared_models4.PageGetProductDataResponse:
        """List products.

        Get all products.

        :keyword offset: The number of items to offset. Default value is None.
        :paramtype offset: int
        :keyword limit: The number of items to return. Default value is None.
        :paramtype limit: int
        :keyword code: The code of the product to search for. Default value is None.
        :paramtype code: str
        :return: PageGetProductDataResponse. The PageGetProductDataResponse is compatible with
         MutableMapping
        :rtype: ~credyt.shared.models.PageGetProductDataResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_credyt_shared_models4.PageGetProductDataResponse] = kwargs.pop("cls", None)

        _request = build_products_list_request(
            offset=offset,
            limit=limit,
            code=code,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_credyt_shared_models4.PageGetProductDataResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def delete(self, product_id: str, **kwargs: Any) -> None:  # pylint: disable=inconsistent-return-statements
        """Delete or archive a product.

        Deletes an existing product. If the product has been used it will be archived.

        :param product_id: The ID of the product to delete or archive. Required.
        :type product_id: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[None] = kwargs.pop("cls", None)

        _request = build_products_delete_request(
            product_id=product_id,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _stream = False
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [204]:
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    @overload
    def create_version(
        self,
        product_id: str,
        body: _productcatalog_models2.CreateProductVersionRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> _productcatalog_models2.CreateProductVersionResponse:
        """Update product.

        Updates an existing product creating a new version.

        :param product_id: The ID of the product to version. Required.
        :type product_id: str
        :param body: Required.
        :type body: ~credytapi.productcatalog.models.CreateProductVersionRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateProductVersionResponse. The CreateProductVersionResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.productcatalog.models.CreateProductVersionResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_version(
        self, product_id: str, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _productcatalog_models2.CreateProductVersionResponse:
        """Update product.

        Updates an existing product creating a new version.

        :param product_id: The ID of the product to version. Required.
        :type product_id: str
        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateProductVersionResponse. The CreateProductVersionResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.productcatalog.models.CreateProductVersionResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_version(
        self, product_id: str, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _productcatalog_models2.CreateProductVersionResponse:
        """Update product.

        Updates an existing product creating a new version.

        :param product_id: The ID of the product to version. Required.
        :type product_id: str
        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateProductVersionResponse. The CreateProductVersionResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.productcatalog.models.CreateProductVersionResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create_version(
        self,
        product_id: str,
        body: Union[_productcatalog_models2.CreateProductVersionRequest, JSON, IO[bytes]],
        **kwargs: Any
    ) -> _productcatalog_models2.CreateProductVersionResponse:
        """Update product.

        Updates an existing product creating a new version.

        :param product_id: The ID of the product to version. Required.
        :type product_id: str
        :param body: Is one of the following types: CreateProductVersionRequest, JSON, IO[bytes]
         Required.
        :type body: ~credytapi.productcatalog.models.CreateProductVersionRequest or JSON or IO[bytes]
        :return: CreateProductVersionResponse. The CreateProductVersionResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.productcatalog.models.CreateProductVersionResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[_productcatalog_models2.CreateProductVersionResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_products_create_version_request(
            product_id=product_id,
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [201]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_productcatalog_models2.CreateProductVersionResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_version(
        self, product_id: str, version: Union[int, str], **kwargs: Any
    ) -> _productcatalog_models2.GetProductVersionResponse:
        """Get a product version's details.

        Get a version of a product.

        :param product_id: The ID of the product to retrieve. Required.
        :type product_id: str
        :param version: The version of the product to retrieve. Use ``default`` for the default
         version. Is either a int type or a str type. Required.
        :type version: int or str
        :return: GetProductVersionResponse. The GetProductVersionResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.productcatalog.models.GetProductVersionResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_productcatalog_models2.GetProductVersionResponse] = kwargs.pop("cls", None)

        _request = build_products_get_version_request(
            product_id=product_id,
            version=version,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_productcatalog_models2.GetProductVersionResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def update_version(
        self,
        product_id: str,
        version: Union[int, str],
        body: _productcatalog_models2.UpdateProductVersionRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> None:
        """Update a product version.

        Update an existing version of a product. Only unpublished versions can be modified.

        :param product_id: The ID of the product to retrieve. Required.
        :type product_id: str
        :param version: The version of the product to retrieve. Use ``default`` for the default
         version. Is either a int type or a str type. Required.
        :type version: int or str
        :param body: Required.
        :type body: ~credytapi.productcatalog.models.UpdateProductVersionRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def update_version(
        self,
        product_id: str,
        version: Union[int, str],
        body: JSON,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> None:
        """Update a product version.

        Update an existing version of a product. Only unpublished versions can be modified.

        :param product_id: The ID of the product to retrieve. Required.
        :type product_id: str
        :param version: The version of the product to retrieve. Use ``default`` for the default
         version. Is either a int type or a str type. Required.
        :type version: int or str
        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def update_version(
        self,
        product_id: str,
        version: Union[int, str],
        body: IO[bytes],
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> None:
        """Update a product version.

        Update an existing version of a product. Only unpublished versions can be modified.

        :param product_id: The ID of the product to retrieve. Required.
        :type product_id: str
        :param version: The version of the product to retrieve. Use ``default`` for the default
         version. Is either a int type or a str type. Required.
        :type version: int or str
        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def update_version(  # pylint: disable=inconsistent-return-statements
        self,
        product_id: str,
        version: Union[int, str],
        body: Union[_productcatalog_models2.UpdateProductVersionRequest, JSON, IO[bytes]],
        **kwargs: Any
    ) -> None:
        """Update a product version.

        Update an existing version of a product. Only unpublished versions can be modified.

        :param product_id: The ID of the product to retrieve. Required.
        :type product_id: str
        :param version: The version of the product to retrieve. Use ``default`` for the default
         version. Is either a int type or a str type. Required.
        :type version: int or str
        :param body: Is one of the following types: UpdateProductVersionRequest, JSON, IO[bytes]
         Required.
        :type body: ~credytapi.productcatalog.models.UpdateProductVersionRequest or JSON or IO[bytes]
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[None] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_products_update_version_request(
            product_id=product_id,
            version=version,
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _stream = False
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [204]:
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    def archive_version(  # pylint: disable=inconsistent-return-statements
        self, product_id: str, version: Union[int, str], **kwargs: Any
    ) -> None:
        """Archive a product version.

        Archives an existing product version making it unavailable for subscription.

        :param product_id: Required.
        :type product_id: str
        :param version: Is either a int type or a str type. Required.
        :type version: int or str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[None] = kwargs.pop("cls", None)

        _request = build_products_archive_version_request(
            product_id=product_id,
            version=version,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _stream = False
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [204]:
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    @overload
    def simulate_usage(
        self,
        product_id: str,
        version: Union[int, str],
        body: _productcatalog_models2.SimulateUsageRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> _productcatalog_models2.SimulateUsageResponse:
        """Simulate usage.

        Simulate usage calculation for a product by sending test usage events.

        :param product_id: Required.
        :type product_id: str
        :param version: Is either a int type or a str type. Required.
        :type version: int or str
        :param body: Required.
        :type body: ~credytapi.productcatalog.models.SimulateUsageRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: SimulateUsageResponse. The SimulateUsageResponse is compatible with MutableMapping
        :rtype: ~credytapi.productcatalog.models.SimulateUsageResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def simulate_usage(
        self,
        product_id: str,
        version: Union[int, str],
        body: JSON,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> _productcatalog_models2.SimulateUsageResponse:
        """Simulate usage.

        Simulate usage calculation for a product by sending test usage events.

        :param product_id: Required.
        :type product_id: str
        :param version: Is either a int type or a str type. Required.
        :type version: int or str
        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: SimulateUsageResponse. The SimulateUsageResponse is compatible with MutableMapping
        :rtype: ~credytapi.productcatalog.models.SimulateUsageResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def simulate_usage(
        self,
        product_id: str,
        version: Union[int, str],
        body: IO[bytes],
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> _productcatalog_models2.SimulateUsageResponse:
        """Simulate usage.

        Simulate usage calculation for a product by sending test usage events.

        :param product_id: Required.
        :type product_id: str
        :param version: Is either a int type or a str type. Required.
        :type version: int or str
        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: SimulateUsageResponse. The SimulateUsageResponse is compatible with MutableMapping
        :rtype: ~credytapi.productcatalog.models.SimulateUsageResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def simulate_usage(
        self,
        product_id: str,
        version: Union[int, str],
        body: Union[_productcatalog_models2.SimulateUsageRequest, JSON, IO[bytes]],
        **kwargs: Any
    ) -> _productcatalog_models2.SimulateUsageResponse:
        """Simulate usage.

        Simulate usage calculation for a product by sending test usage events.

        :param product_id: Required.
        :type product_id: str
        :param version: Is either a int type or a str type. Required.
        :type version: int or str
        :param body: Is one of the following types: SimulateUsageRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.productcatalog.models.SimulateUsageRequest or JSON or IO[bytes]
        :return: SimulateUsageResponse. The SimulateUsageResponse is compatible with MutableMapping
        :rtype: ~credytapi.productcatalog.models.SimulateUsageResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[_productcatalog_models2.SimulateUsageResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_products_simulate_usage_request(
            product_id=product_id,
            version=version,
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_productcatalog_models2.SimulateUsageResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_subscribers(
        self, product_id: str, *, offset: Optional[int] = None, limit: Optional[int] = None, **kwargs: Any
    ) -> _credyt_shared_models4.PageProductSubscriberResponse:
        """List product subscribers.

        Returns a paginated list of customers subscribed to this product.

        :param product_id: The ID of the product rate plan to retrieve subscribers for. Required.
        :type product_id: str
        :keyword offset: The number of items to offset. Default value is None.
        :paramtype offset: int
        :keyword limit: The number of items to return. Default value is None.
        :paramtype limit: int
        :return: PageProductSubscriberResponse. The PageProductSubscriberResponse is compatible with
         MutableMapping
        :rtype: ~credyt.shared.models.PageProductSubscriberResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_credyt_shared_models4.PageProductSubscriberResponse] = kwargs.pop("cls", None)

        _request = build_products_get_subscribers_request(
            product_id=product_id,
            offset=offset,
            limit=limit,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_credyt_shared_models4.PageProductSubscriberResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore


class CustomersOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`customers` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

    @overload
    def create(
        self, body: _models1.CreateCustomerRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateCustomerResponse:
        """Create a customer.

        Create a new customer.

        :param body: Required.
        :type body: ~credytapi.models.CreateCustomerRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateCustomerResponse. The CreateCustomerResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateCustomerResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create(
        self, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateCustomerResponse:
        """Create a customer.

        Create a new customer.

        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateCustomerResponse. The CreateCustomerResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateCustomerResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create(
        self, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateCustomerResponse:
        """Create a customer.

        Create a new customer.

        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateCustomerResponse. The CreateCustomerResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateCustomerResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create(
        self, body: Union[_models1.CreateCustomerRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models1.CreateCustomerResponse:
        """Create a customer.

        Create a new customer.

        :param body: Is one of the following types: CreateCustomerRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.CreateCustomerRequest or JSON or IO[bytes]
        :return: CreateCustomerResponse. The CreateCustomerResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateCustomerResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[_models1.CreateCustomerResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_customers_create_request(
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [201]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.CreateCustomerResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def list(
        self,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        customer_id: Optional[str] = None,
        external_id: Optional[str] = None,
        email: Optional[str] = None,
        name: Optional[str] = None,
        status: Optional[Union[str, _models1.CustomerSubscriptionStatus]] = None,
        **kwargs: Any
    ) -> _credyt_shared_models4.PageCustomerSummary:
        """List customers.

        Returns a paged list of customers.

        When ``external_id`` is provided, the response will be a 303 See Other redirect to the specific
        customer resource if a match is found, or a 404 Not Found if no match exists.

        When ``email`` is provided, the response will be a filtered list of customers with that email
        address (which may be empty if no match is found).

        :keyword offset: The number of items to offset. Default value is None.
        :paramtype offset: int
        :keyword limit: The number of items to return. Default value is None.
        :paramtype limit: int
        :keyword customer_id: Filter customers by customer ID. Returns a list of matching customers.
         Default value is None.
        :paramtype customer_id: str
        :keyword external_id: The external ID of the customer to search for. Default value is None.
        :paramtype external_id: str
        :keyword email: Filter customers by email address. Returns a list of matching customers.
         Default value is None.
        :paramtype email: str
        :keyword name: Filter customers by name. Returns a list of matching customers. Default value is
         None.
        :paramtype name: str
        :keyword status: Filter customers by active subcriptions. Returns a list of matching customers.
         Known values are: "active" and "inactive". Default value is None.
        :paramtype status: str or ~credytapi.models.CustomerSubscriptionStatus
        :return: PageCustomerSummary. The PageCustomerSummary is compatible with MutableMapping
        :rtype: ~credyt.shared.models.PageCustomerSummary
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_credyt_shared_models4.PageCustomerSummary] = kwargs.pop("cls", None)

        _request = build_customers_list_request(
            offset=offset,
            limit=limit,
            customer_id=customer_id,
            external_id=external_id,
            email=email,
            name=name,
            status=status,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_credyt_shared_models4.PageCustomerSummary, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get(self, customer_id: str, **kwargs: Any) -> _models1.GetCustomerResponse:
        """Get a customer's details.

        Returns a customer's details.

        :param customer_id: The ID of the customer to retrieve. Required.
        :type customer_id: str
        :return: GetCustomerResponse. The GetCustomerResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.GetCustomerResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_models1.GetCustomerResponse] = kwargs.pop("cls", None)

        _request = build_customers_get_request(
            customer_id=customer_id,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.GetCustomerResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def update(
        self,
        customer_id: str,
        body: _models1.UpdateCustomerRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> None:
        """Update a customer.

        Update a customer.

        :param customer_id: Required.
        :type customer_id: str
        :param body: Required.
        :type body: ~credytapi.models.UpdateCustomerRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def update(self, customer_id: str, body: JSON, *, content_type: str = "application/json", **kwargs: Any) -> None:
        """Update a customer.

        Update a customer.

        :param customer_id: Required.
        :type customer_id: str
        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def update(
        self, customer_id: str, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> None:
        """Update a customer.

        Update a customer.

        :param customer_id: Required.
        :type customer_id: str
        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def update(  # pylint: disable=inconsistent-return-statements
        self, customer_id: str, body: Union[_models1.UpdateCustomerRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> None:
        """Update a customer.

        Update a customer.

        :param customer_id: Required.
        :type customer_id: str
        :param body: Is one of the following types: UpdateCustomerRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.UpdateCustomerRequest or JSON or IO[bytes]
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[None] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_customers_update_request(
            customer_id=customer_id,
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _stream = False
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [204]:
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    @overload
    def create_subscription(
        self,
        customer_id: str,
        body: _models1.CreateCustomerSubscription,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> _models1.CustomerSubscription:
        """Add a subscription to a customer.

        Adds a new subscription to a customer.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Required.
        :type body: ~credytapi.models.CreateCustomerSubscription
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CustomerSubscription. The CustomerSubscription is compatible with MutableMapping
        :rtype: ~credytapi.models.CustomerSubscription
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_subscription(
        self, customer_id: str, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CustomerSubscription:
        """Add a subscription to a customer.

        Adds a new subscription to a customer.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CustomerSubscription. The CustomerSubscription is compatible with MutableMapping
        :rtype: ~credytapi.models.CustomerSubscription
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_subscription(
        self, customer_id: str, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CustomerSubscription:
        """Add a subscription to a customer.

        Adds a new subscription to a customer.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CustomerSubscription. The CustomerSubscription is compatible with MutableMapping
        :rtype: ~credytapi.models.CustomerSubscription
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create_subscription(
        self, customer_id: str, body: Union[_models1.CreateCustomerSubscription, JSON, IO[bytes]], **kwargs: Any
    ) -> _models1.CustomerSubscription:
        """Add a subscription to a customer.

        Adds a new subscription to a customer.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Is one of the following types: CreateCustomerSubscription, JSON, IO[bytes]
         Required.
        :type body: ~credytapi.models.CreateCustomerSubscription or JSON or IO[bytes]
        :return: CustomerSubscription. The CustomerSubscription is compatible with MutableMapping
        :rtype: ~credytapi.models.CustomerSubscription
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[_models1.CustomerSubscription] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_customers_create_subscription_request(
            customer_id=customer_id,
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [201]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.CustomerSubscription, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def update_subscription(
        self,
        customer_id: str,
        subscription_id: str,
        body: _models1.UpdateCustomerSubscriptionRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> None:
        """Update a subscription.

        Updates a customer's subscription.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param subscription_id: The ID of the subscription. Required.
        :type subscription_id: str
        :param body: Required.
        :type body: ~credytapi.models.UpdateCustomerSubscriptionRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def update_subscription(
        self,
        customer_id: str,
        subscription_id: str,
        body: JSON,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> None:
        """Update a subscription.

        Updates a customer's subscription.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param subscription_id: The ID of the subscription. Required.
        :type subscription_id: str
        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def update_subscription(
        self,
        customer_id: str,
        subscription_id: str,
        body: IO[bytes],
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> None:
        """Update a subscription.

        Updates a customer's subscription.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param subscription_id: The ID of the subscription. Required.
        :type subscription_id: str
        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def update_subscription(  # pylint: disable=inconsistent-return-statements
        self,
        customer_id: str,
        subscription_id: str,
        body: Union[_models1.UpdateCustomerSubscriptionRequest, JSON, IO[bytes]],
        **kwargs: Any
    ) -> None:
        """Update a subscription.

        Updates a customer's subscription.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param subscription_id: The ID of the subscription. Required.
        :type subscription_id: str
        :param body: Is one of the following types: UpdateCustomerSubscriptionRequest, JSON, IO[bytes]
         Required.
        :type body: ~credytapi.models.UpdateCustomerSubscriptionRequest or JSON or IO[bytes]
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[None] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_customers_update_subscription_request(
            customer_id=customer_id,
            subscription_id=subscription_id,
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _stream = False
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [204]:
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    @overload
    def update_subscription_product(
        self,
        customer_id: str,
        subscription_id: str,
        product_id: str,
        body: _models1.UpdateCustomerSubscriptionProductRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> None:
        """Update a subscription product.

        Updates a customer's subscription product.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param subscription_id: The ID of the subscription. Required.
        :type subscription_id: str
        :param product_id: The ID of the product. Required.
        :type product_id: str
        :param body: Required.
        :type body: ~credytapi.models.UpdateCustomerSubscriptionProductRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def update_subscription_product(
        self,
        customer_id: str,
        subscription_id: str,
        product_id: str,
        body: JSON,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> None:
        """Update a subscription product.

        Updates a customer's subscription product.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param subscription_id: The ID of the subscription. Required.
        :type subscription_id: str
        :param product_id: The ID of the product. Required.
        :type product_id: str
        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def update_subscription_product(
        self,
        customer_id: str,
        subscription_id: str,
        product_id: str,
        body: IO[bytes],
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> None:
        """Update a subscription product.

        Updates a customer's subscription product.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param subscription_id: The ID of the subscription. Required.
        :type subscription_id: str
        :param product_id: The ID of the product. Required.
        :type product_id: str
        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def update_subscription_product(  # pylint: disable=inconsistent-return-statements
        self,
        customer_id: str,
        subscription_id: str,
        product_id: str,
        body: Union[_models1.UpdateCustomerSubscriptionProductRequest, JSON, IO[bytes]],
        **kwargs: Any
    ) -> None:
        """Update a subscription product.

        Updates a customer's subscription product.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param subscription_id: The ID of the subscription. Required.
        :type subscription_id: str
        :param product_id: The ID of the product. Required.
        :type product_id: str
        :param body: Is one of the following types: UpdateCustomerSubscriptionProductRequest, JSON,
         IO[bytes] Required.
        :type body: ~credytapi.models.UpdateCustomerSubscriptionProductRequest or JSON or IO[bytes]
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[None] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_customers_update_subscription_product_request(
            customer_id=customer_id,
            subscription_id=subscription_id,
            product_id=product_id,
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _stream = False
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [204]:
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore


class TopUpsOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`top_ups` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

    @overload
    def initiate(
        self, body: _models1.InitiateTopUpRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.InitiateTopUpResponse:
        """Initiate top-up.

        Initiates a top-up to a customer's wallet.

        :param body: Required.
        :type body: ~credytapi.models.InitiateTopUpRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: InitiateTopUpResponse. The InitiateTopUpResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.InitiateTopUpResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def initiate(
        self, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.InitiateTopUpResponse:
        """Initiate top-up.

        Initiates a top-up to a customer's wallet.

        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: InitiateTopUpResponse. The InitiateTopUpResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.InitiateTopUpResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def initiate(
        self, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.InitiateTopUpResponse:
        """Initiate top-up.

        Initiates a top-up to a customer's wallet.

        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: InitiateTopUpResponse. The InitiateTopUpResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.InitiateTopUpResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def initiate(
        self, body: Union[_models1.InitiateTopUpRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models1.InitiateTopUpResponse:
        """Initiate top-up.

        Initiates a top-up to a customer's wallet.

        :param body: Is one of the following types: InitiateTopUpRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.InitiateTopUpRequest or JSON or IO[bytes]
        :return: InitiateTopUpResponse. The InitiateTopUpResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.InitiateTopUpResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[_models1.InitiateTopUpResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_top_ups_initiate_request(
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [201]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.InitiateTopUpResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get(self, top_up_id: str, **kwargs: Any) -> _models1.GetTopUpResponse:
        """Get a top-up's details.

        Returns an existing top-ups.

        :param top_up_id: The ID of the top-up to retrieve. Required.
        :type top_up_id: str
        :return: GetTopUpResponse. The GetTopUpResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.GetTopUpResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_models1.GetTopUpResponse] = kwargs.pop("cls", None)

        _request = build_top_ups_get_request(
            top_up_id=top_up_id,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.GetTopUpResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore


class EventsOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`events` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

    @overload
    def send_usage(self, body: _models1.UsageRequest, *, content_type: str = "application/json", **kwargs: Any) -> None:
        """Submit events.

        Submit usage events for a customer.

        :param body: The customer usage data. Required.
        :type body: ~credytapi.models.UsageRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def send_usage(self, body: JSON, *, content_type: str = "application/json", **kwargs: Any) -> None:
        """Submit events.

        Submit usage events for a customer.

        :param body: The customer usage data. Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def send_usage(self, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any) -> None:
        """Submit events.

        Submit usage events for a customer.

        :param body: The customer usage data. Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def send_usage(  # pylint: disable=inconsistent-return-statements
        self, body: Union[_models1.UsageRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> None:
        """Submit events.

        Submit usage events for a customer.

        :param body: The customer usage data. Is one of the following types: UsageRequest, JSON,
         IO[bytes] Required.
        :type body: ~credytapi.models.UsageRequest or JSON or IO[bytes]
        :return: None
        :rtype: None
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[None] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_events_send_usage_request(
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _stream = False
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [204]:
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    def list(
        self,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        event_id: Optional[str] = None,
        customer_id: Optional[str] = None,
        customer_external_id: Optional[str] = None,
        subject: Optional[str] = None,
        period_from: Optional[datetime.date] = None,
        period_to: Optional[datetime.date] = None,
        event_types: Optional[str] = None,
        has_fees: Optional[bool] = None,
        **kwargs: Any
    ) -> _credyt_shared_models4.PageListEventsItem:
        """List events.

        Returns a paged list of events ordered by submission date in descending order.

        :keyword offset: The number of items to offset. Default value is None.
        :paramtype offset: int
        :keyword limit: The number of items to return. Default value is None.
        :paramtype limit: int
        :keyword event_id: The event ID to filter by. Default value is None.
        :paramtype event_id: str
        :keyword customer_id: The ID of the customer to filter by. Default value is None.
        :paramtype customer_id: str
        :keyword customer_external_id: The external ID of the customer to filter by. Default value is
         None.
        :paramtype customer_external_id: str
        :keyword subject: The subject to filter by. Default value is None.
        :paramtype subject: str
        :keyword period_from: Filter events to those that occurred on or after this date (inclusive).
         Format: YYYY-MM-DD. Default value is None.
        :paramtype period_from: ~datetime.date
        :keyword period_to: Filter events to those that occurred on or before this date (inclusive).
         Format: YYYY-MM-DD. Default value is None.
        :paramtype period_to: ~datetime.date
        :keyword event_types: Comma-separated list of event types to filter by. Default value is None.
        :paramtype event_types: str
        :keyword has_fees: Indicates whether to filter by events that have fees associated with them.
         Default value is None.
        :paramtype has_fees: bool
        :return: PageListEventsItem. The PageListEventsItem is compatible with MutableMapping
        :rtype: ~credyt.shared.models.PageListEventsItem
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_credyt_shared_models4.PageListEventsItem] = kwargs.pop("cls", None)

        _request = build_events_list_request(
            offset=offset,
            limit=limit,
            event_id=event_id,
            customer_id=customer_id,
            customer_external_id=customer_external_id,
            subject=subject,
            period_from=period_from,
            period_to=period_to,
            event_types=event_types,
            has_fees=has_fees,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_credyt_shared_models4.PageListEventsItem, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get(self, event_id: str, **kwargs: Any) -> _models1.GetEventResponse:
        """Get an event's details.

        Returns an event's details and any generated usage fees.

        :param event_id: The ID of the event to retrieve. Required.
        :type event_id: str
        :return: GetEventResponse. The GetEventResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.GetEventResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_models1.GetEventResponse] = kwargs.pop("cls", None)

        _request = build_events_get_request(
            event_id=event_id,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.GetEventResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore


class AccountsOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`accounts` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

    @overload
    def create(
        self, body: _models1.CreateAccountRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateAccountResponse:
        """Create account.

        Create a new connected account.

        :param body: Required.
        :type body: ~credytapi.models.CreateAccountRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateAccountResponse. The CreateAccountResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateAccountResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create(
        self, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateAccountResponse:
        """Create account.

        Create a new connected account.

        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateAccountResponse. The CreateAccountResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateAccountResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create(
        self, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateAccountResponse:
        """Create account.

        Create a new connected account.

        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateAccountResponse. The CreateAccountResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateAccountResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create(
        self, body: Union[_models1.CreateAccountRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models1.CreateAccountResponse:
        """Create account.

        Create a new connected account.

        :param body: Is one of the following types: CreateAccountRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.CreateAccountRequest or JSON or IO[bytes]
        :return: CreateAccountResponse. The CreateAccountResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateAccountResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
        _params = kwargs.pop("params", {}) or {}

        content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
        cls: ClsType[_models1.CreateAccountResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_accounts_create_request(
            content_type=content_type,
            content=_content,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [201]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            error = None
            if response.status_code == 400:
                error = _failsafe_deserialize(_models1.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models1.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.CreateAccountResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def list(
        self,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        external_id: Optional[str] = None,
        **kwargs: Any
    ) -> _credyt_shared_models4.PageConnectedAccount:
        """List accounts.

        Returns a paged list of connected accounts.

        :keyword offset: The number of items to offset. Default value is None.
        :paramtype offset: int
        :keyword limit: The number of items to return. Default value is None.
        :paramtype limit: int
        :keyword external_id: The external ID of the connected account to search for. Default value is
         None.
        :paramtype external_id: str
        :return: PageConnectedAccount. The PageConnectedAccount is compatible with MutableMapping
        :rtype: ~credyt.shared.models.PageConnectedAccount
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_credyt_shared_models4.PageConnectedAccount] = kwargs.pop("cls", None)

        _request = build_accounts_list_request(
            offset=offset,
            limit=limit,
            external_id=external_id,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_credyt_shared_models4.PageConnectedAccount, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get(self, account_id: str, **kwargs: Any) -> _models1.ConnectedAccount:
        """Get an account's details.

        Returns a connected account's details.

        :param account_id: The ID of the account to retrieve. Required.
        :type account_id: str
        :return: ConnectedAccount. The ConnectedAccount is compatible with MutableMapping
        :rtype: ~credytapi.models.ConnectedAccount
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_models1.ConnectedAccount] = kwargs.pop("cls", None)

        _request = build_accounts_get_request(
            account_id=account_id,
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.ConnectedAccount, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_context(self, **kwargs: Any) -> _models1.AccountContext:
        """Get current account context.

        Returns context about the current account based on the provided API key.

        :return: AccountContext. The AccountContext is compatible with MutableMapping
        :rtype: ~credytapi.models.AccountContext
        :raises ~corehttp.exceptions.HttpResponseError:
        """
        error_map: MutableMapping = {
            401: ClientAuthenticationError,
            404: ResourceNotFoundError,
            409: ResourceExistsError,
            304: ResourceNotModifiedError,
        }
        error_map.update(kwargs.pop("error_map", {}) or {})

        _headers = kwargs.pop("headers", {}) or {}
        _params = kwargs.pop("params", {}) or {}

        cls: ClsType[_models1.AccountContext] = kwargs.pop("cls", None)

        _request = build_accounts_get_context_request(
            headers=_headers,
            params=_params,
        )
        path_format_arguments = {
            "endpoint": self._serialize.url("self._config.endpoint", self._config.endpoint, "str", skip_quote=True),
        }
        _request.url = self._client.format_url(_request.url, **path_format_arguments)

        _decompress = kwargs.pop("decompress", True)
        _stream = kwargs.pop("stream", False)
        pipeline_response: PipelineResponse = self._client.pipeline.run(_request, stream=_stream, **kwargs)

        response = pipeline_response.http_response

        if response.status_code not in [200]:
            if _stream:
                try:
                    response.read()  # Load the body in memory and close the socket
                except (StreamConsumedError, StreamClosedError):
                    pass
            map_error(status_code=response.status_code, response=response, error_map=error_map)
            raise HttpResponseError(response=response)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.AccountContext, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore
