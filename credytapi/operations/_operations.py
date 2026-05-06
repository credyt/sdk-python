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

from .. import models as _models
from .._configuration import CredytApiClientConfiguration
from .._utils.model_base import SdkJSONEncoder, _deserialize, _failsafe_deserialize
from .._utils.serialization import Deserializer, Serializer

JSON = MutableMapping[str, Any]
T = TypeVar("T")
ClsType = Optional[Callable[[PipelineResponse[HttpRequest, HttpResponse], T, dict[str, Any]], Any]]
List = list

_SERIALIZER = Serializer()
_SERIALIZER.client_side_validation = False


def build_billing_portal_create_portal_session_request(**kwargs: Any) -> HttpRequest:  # pylint: disable=name-too-long
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/billing-portal/sessions"

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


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
    status: Optional[Union[str, _models.CustomerSubscriptionStatus]] = None,
    **kwargs: Any,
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
    **kwargs: Any,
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


def build_wallets_customer_wallet_ops_get_customer_wallet_request(  # pylint: disable=name-too-long
    customer_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/customers/{customerId}/wallet"
    path_format_arguments = {
        "customerId": _SERIALIZER.url("customer_id", customer_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


def build_wallets_customer_wallet_ops_get_account_request(  # pylint: disable=name-too-long
    customer_id: str, account_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/customers/{customerId}/wallet/{accountId}"
    path_format_arguments = {
        "customerId": _SERIALIZER.url("customer_id", customer_id, "str"),
        "accountId": _SERIALIZER.url("account_id", account_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


def build_wallets_customer_wallet_ops_create_adjustment_request(  # pylint: disable=name-too-long
    customer_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/customers/{customerId}/wallet/adjustments"
    path_format_arguments = {
        "customerId": _SERIALIZER.url("customer_id", customer_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_wallets_customer_wallet_ops_get_transaction_request(  # pylint: disable=name-too-long
    customer_id: str, transaction_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/customers/{customerId}/wallet/transactions/{transactionId}"
    path_format_arguments = {
        "customerId": _SERIALIZER.url("customer_id", customer_id, "str"),
        "transactionId": _SERIALIZER.url("transaction_id", transaction_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


def build_wallets_customer_wallet_ops_create_charge_request(  # pylint: disable=name-too-long
    customer_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/customers/{customerId}/wallet/charges"
    path_format_arguments = {
        "customerId": _SERIALIZER.url("customer_id", customer_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_wallets_customer_wallet_ops_get_credit_grants_request(  # pylint: disable=name-too-long
    customer_id: str,
    account_id: str,
    *,
    offset: Optional[int] = None,
    limit: Optional[int] = None,
    purpose: Optional[str] = None,
    exclude_expired: Optional[bool] = None,
    effective_from: Optional[datetime.datetime] = None,
    effective_to: Optional[datetime.datetime] = None,
    expired_from: Optional[datetime.datetime] = None,
    expired_to: Optional[datetime.datetime] = None,
    **kwargs: Any,
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
    _params = case_insensitive_dict(kwargs.pop("params", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/customers/{customerId}/wallet/{accountId}/grants"
    path_format_arguments = {
        "customerId": _SERIALIZER.url("customer_id", customer_id, "str"),
        "accountId": _SERIALIZER.url("account_id", account_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct parameters
    if offset is not None:
        _params["offset"] = _SERIALIZER.query("offset", offset, "int")
    if limit is not None:
        _params["limit"] = _SERIALIZER.query("limit", limit, "int")
    if purpose is not None:
        _params["purpose"] = _SERIALIZER.query("purpose", purpose, "str")
    if exclude_expired is not None:
        _params["exclude_expired"] = _SERIALIZER.query("exclude_expired", exclude_expired, "bool")
    if effective_from is not None:
        _params["effective_from"] = _SERIALIZER.query("effective_from", effective_from, "iso-8601")
    if effective_to is not None:
        _params["effective_to"] = _SERIALIZER.query("effective_to", effective_to, "iso-8601")
    if expired_from is not None:
        _params["expired_from"] = _SERIALIZER.query("expired_from", expired_from, "iso-8601")
    if expired_to is not None:
        _params["expired_to"] = _SERIALIZER.query("expired_to", expired_to, "iso-8601")

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, params=_params, headers=_headers, **kwargs)


def build_vendors_vendors_ops_create_vendor_request(**kwargs: Any) -> HttpRequest:  # pylint: disable=name-too-long
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/vendors"

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_vendors_vendors_ops_list_vendors_request(  # pylint: disable=name-too-long
    *, offset: Optional[int] = None, limit: Optional[int] = None, external_id: Optional[str] = None, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
    _params = case_insensitive_dict(kwargs.pop("params", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/vendors"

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


def build_vendors_vendors_ops_get_vendor_request(  # pylint: disable=name-too-long
    vendor_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/vendors/{vendorId}"
    path_format_arguments = {
        "vendorId": _SERIALIZER.url("vendor_id", vendor_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


def build_webhooks_webhooks_create_webhook_destination_request(  # pylint: disable=name-too-long
    **kwargs: Any,
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/webhooks"

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_webhooks_webhooks_list_webhook_destinations_request(  # pylint: disable=name-too-long
    *, enabled: Optional[bool] = None, connect: Optional[bool] = None, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
    _params = case_insensitive_dict(kwargs.pop("params", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/webhooks"

    # Construct parameters
    if enabled is not None:
        _params["enabled"] = _SERIALIZER.query("enabled", enabled, "bool")
    if connect is not None:
        _params["connect"] = _SERIALIZER.query("connect", connect, "bool")

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, params=_params, headers=_headers, **kwargs)


def build_webhooks_webhooks_get_webhook_destination_request(  # pylint: disable=name-too-long
    webhook_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/webhooks/{webhookId}"
    path_format_arguments = {
        "webhookId": _SERIALIZER.url("webhook_id", webhook_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, headers=_headers, **kwargs)


def build_webhooks_webhooks_update_webhook_destination_request(  # pylint: disable=name-too-long
    webhook_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: Optional[str] = kwargs.pop("content_type", _headers.pop("Content-Type", None))
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/webhooks/{webhookId}"
    path_format_arguments = {
        "webhookId": _SERIALIZER.url("webhook_id", webhook_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    if content_type is not None:
        _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="PATCH", url=_url, headers=_headers, **kwargs)


def build_webhooks_webhooks_delete_webhook_destination_request(  # pylint: disable=name-too-long
    webhook_id: str, **kwargs: Any
) -> HttpRequest:
    # Construct URL
    _url = "/webhooks/{webhookId}"
    path_format_arguments = {
        "webhookId": _SERIALIZER.url("webhook_id", webhook_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    return HttpRequest(method="DELETE", url=_url, **kwargs)


def build_webhooks_webhooks_test_webhook_destination_request(  # pylint: disable=name-too-long
    webhook_id: str, topic: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: str = kwargs.pop("content_type")
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/webhooks/{webhookId}/test/{topic}"
    path_format_arguments = {
        "webhookId": _SERIALIZER.url("webhook_id", webhook_id, "str"),
        "topic": _SERIALIZER.url("topic", topic, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_webhooks_webhooks_test_connected_webhook_destination_request(  # pylint: disable=name-too-long
    webhook_id: str, topic: str, connected_account_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: str = kwargs.pop("content_type")
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/webhooks/{webhookId}/test/{topic}/{connectedAccountId}"
    path_format_arguments = {
        "webhookId": _SERIALIZER.url("webhook_id", webhook_id, "str"),
        "topic": _SERIALIZER.url("topic", topic, "str"),
        "connectedAccountId": _SERIALIZER.url("connected_account_id", connected_account_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_webhooks_webhooks_test_webhook_destinations_request(  # pylint: disable=name-too-long
    topic: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: str = kwargs.pop("content_type")
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/webhooks/test/{topic}"
    path_format_arguments = {
        "topic": _SERIALIZER.url("topic", topic, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_webhooks_webhooks_test_connected_webhook_destinations_request(  # pylint: disable=name-too-long
    topic: str, connected_account_id: str, **kwargs: Any
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})

    content_type: str = kwargs.pop("content_type")
    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/webhooks/test/{topic}/{connectedAccountId}"
    path_format_arguments = {
        "topic": _SERIALIZER.url("topic", topic, "str"),
        "connectedAccountId": _SERIALIZER.url("connected_account_id", connected_account_id, "str"),
    }

    _url: str = _url.format(**path_format_arguments)  # type: ignore

    # Construct headers
    _headers["Content-Type"] = _SERIALIZER.header("content_type", content_type, "str")
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="POST", url=_url, headers=_headers, **kwargs)


def build_webhooks_webhooks_list_events_request(  # pylint: disable=name-too-long
    *,
    limit: Optional[int] = None,
    next: Optional[str] = None,
    prev: Optional[str] = None,
    destination_id: Optional[str] = None,
    status: Optional[Union[str, _models.WebhookEventStatus]] = None,
    time_gte: Optional[datetime.datetime] = None,
    time_lte: Optional[datetime.datetime] = None,
    **kwargs: Any,
) -> HttpRequest:
    _headers = case_insensitive_dict(kwargs.pop("headers", {}) or {})
    _params = case_insensitive_dict(kwargs.pop("params", {}) or {})

    accept = _headers.pop("Accept", "application/json")

    # Construct URL
    _url = "/webhooks/events"

    # Construct parameters
    if limit is not None:
        _params["limit"] = _SERIALIZER.query("limit", limit, "int")
    if next is not None:
        _params["next"] = _SERIALIZER.query("next", next, "str")
    if prev is not None:
        _params["prev"] = _SERIALIZER.query("prev", prev, "str")
    if destination_id is not None:
        _params["destination_id"] = _SERIALIZER.query("destination_id", destination_id, "str")
    if status is not None:
        _params["status"] = _SERIALIZER.query("status", status, "str")
    if time_gte is not None:
        _params["time_gte"] = _SERIALIZER.query("time_gte", time_gte, "iso-8601")
    if time_lte is not None:
        _params["time_lte"] = _SERIALIZER.query("time_lte", time_lte, "iso-8601")

    # Construct headers
    _headers["Accept"] = _SERIALIZER.header("accept", accept, "str")

    return HttpRequest(method="GET", url=_url, params=_params, headers=_headers, **kwargs)


class WalletsOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`wallets` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

        self.customer_wallet_ops = WalletsCustomerWalletOpsOperations(
            self._client, self._config, self._serialize, self._deserialize
        )


class BillingPortalOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`billing_portal` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

    @overload
    def create_portal_session(
        self, body: _models.CreateSessionRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateSessionResponse:
        """Create a portal session.

        Creates a new session for the customer billing portal.

        :param body: Required.
        :type body: ~credytapi.models.CreateSessionRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateSessionResponse. The CreateSessionResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateSessionResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_portal_session(
        self, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateSessionResponse:
        """Create a portal session.

        Creates a new session for the customer billing portal.

        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateSessionResponse. The CreateSessionResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateSessionResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_portal_session(
        self, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateSessionResponse:
        """Create a portal session.

        Creates a new session for the customer billing portal.

        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateSessionResponse. The CreateSessionResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateSessionResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create_portal_session(
        self, body: Union[_models.CreateSessionRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.CreateSessionResponse:
        """Create a portal session.

        Creates a new session for the customer billing portal.

        :param body: Is one of the following types: CreateSessionRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.CreateSessionRequest or JSON or IO[bytes]
        :return: CreateSessionResponse. The CreateSessionResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateSessionResponse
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
        cls: ClsType[_models.CreateSessionResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_billing_portal_create_portal_session_request(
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.CreateSessionResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore


class VendorsOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`vendors` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

        self.vendors_ops = VendorsVendorsOpsOperations(self._client, self._config, self._serialize, self._deserialize)


class WebhooksOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`webhooks` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

        self.webhooks = WebhooksWebhooksOperations(self._client, self._config, self._serialize, self._deserialize)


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
        self, body: _models.CreateAssetRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateAssetResponse:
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
    ) -> _models.CreateAssetResponse:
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
    ) -> _models.CreateAssetResponse:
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
        self, body: Union[_models.CreateAssetRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.CreateAssetResponse:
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
        cls: ClsType[_models.CreateAssetResponse] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.CreateAssetResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def list(
        self, *, offset: Optional[int] = None, limit: Optional[int] = None, **kwargs: Any
    ) -> _models.PageListAssetsItem:
        """List assets.

        Returns a paged list of assets sorted by code alphabetically.

        :keyword offset: The number of items to offset. Default value is None.
        :paramtype offset: int
        :keyword limit: The number of items to return. Default value is None.
        :paramtype limit: int
        :return: PageListAssetsItem. The PageListAssetsItem is compatible with MutableMapping
        :rtype: ~credytapi.models.PageListAssetsItem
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

        cls: ClsType[_models.PageListAssetsItem] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.PageListAssetsItem, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get(self, asset_code: str, **kwargs: Any) -> _models.GetAssetResponse:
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

        cls: ClsType[_models.GetAssetResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.GetAssetResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def add_rate(
        self,
        asset_code: str,
        body: _models.AddAssetRateRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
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
        self, asset_code: str, body: Union[_models.AddAssetRateRequest, JSON, IO[bytes]], **kwargs: Any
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    @overload
    def quote(
        self, asset_code: str, body: _models.QuoteAssetRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.QuoteAssetResponse:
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
    ) -> _models.QuoteAssetResponse:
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
    ) -> _models.QuoteAssetResponse:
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
        self, asset_code: str, body: Union[_models.QuoteAssetRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.QuoteAssetResponse:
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
        cls: ClsType[_models.QuoteAssetResponse] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.QuoteAssetResponse, response.json())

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
        self, body: _models.CreateProductRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateProductResponse:
        """Create a product.

        Creates a new product.

        :param body: Required.
        :type body: ~credytapi.models.CreateProductRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateProductResponse. The CreateProductResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateProductResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create(
        self, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateProductResponse:
        """Create a product.

        Creates a new product.

        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateProductResponse. The CreateProductResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateProductResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create(
        self, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateProductResponse:
        """Create a product.

        Creates a new product.

        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateProductResponse. The CreateProductResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateProductResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create(
        self, body: Union[_models.CreateProductRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.CreateProductResponse:
        """Create a product.

        Creates a new product.

        :param body: Is one of the following types: CreateProductRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.CreateProductRequest or JSON or IO[bytes]
        :return: CreateProductResponse. The CreateProductResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateProductResponse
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
        cls: ClsType[_models.CreateProductResponse] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.CreateProductResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get(self, product_id: str, **kwargs: Any) -> _models.GetProductResponse:
        """Get a product's details.

        Gets the details of an existing product and its versions.

        :param product_id: The ID of the product to retrieve. Required.
        :type product_id: str
        :return: GetProductResponse. The GetProductResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.GetProductResponse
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

        cls: ClsType[_models.GetProductResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.GetProductResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def list(
        self, *, offset: Optional[int] = None, limit: Optional[int] = None, code: Optional[str] = None, **kwargs: Any
    ) -> _models.PageGetProductDataResponse:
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
        :rtype: ~credytapi.models.PageGetProductDataResponse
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

        cls: ClsType[_models.PageGetProductDataResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.PageGetProductDataResponse, response.json())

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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    @overload
    def create_version(
        self,
        product_id: str,
        body: _models.CreateProductVersionRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
    ) -> _models.CreateProductVersionResponse:
        """Update product.

        Updates an existing product creating a new version.

        :param product_id: The ID of the product to version. Required.
        :type product_id: str
        :param body: Required.
        :type body: ~credytapi.models.CreateProductVersionRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateProductVersionResponse. The CreateProductVersionResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.models.CreateProductVersionResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_version(
        self, product_id: str, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateProductVersionResponse:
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
        :rtype: ~credytapi.models.CreateProductVersionResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_version(
        self, product_id: str, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateProductVersionResponse:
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
        :rtype: ~credytapi.models.CreateProductVersionResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create_version(
        self, product_id: str, body: Union[_models.CreateProductVersionRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.CreateProductVersionResponse:
        """Update product.

        Updates an existing product creating a new version.

        :param product_id: The ID of the product to version. Required.
        :type product_id: str
        :param body: Is one of the following types: CreateProductVersionRequest, JSON, IO[bytes]
         Required.
        :type body: ~credytapi.models.CreateProductVersionRequest or JSON or IO[bytes]
        :return: CreateProductVersionResponse. The CreateProductVersionResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.models.CreateProductVersionResponse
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
        cls: ClsType[_models.CreateProductVersionResponse] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.CreateProductVersionResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_version(
        self, product_id: str, version: Union[int, str], **kwargs: Any
    ) -> _models.GetProductVersionResponse:
        """Get a product version's details.

        Get a version of a product.

        :param product_id: The ID of the product to retrieve. Required.
        :type product_id: str
        :param version: The version of the product to retrieve. Use ``default`` for the default
         version. Is either a int type or a str type. Required.
        :type version: int or str
        :return: GetProductVersionResponse. The GetProductVersionResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.models.GetProductVersionResponse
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

        cls: ClsType[_models.GetProductVersionResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.GetProductVersionResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def update_version(
        self,
        product_id: str,
        version: Union[int, str],
        body: _models.UpdateProductVersionRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
    ) -> None:
        """Update a product version.

        Update an existing version of a product. Only unpublished versions can be modified.

        :param product_id: The ID of the product to retrieve. Required.
        :type product_id: str
        :param version: The version of the product to retrieve. Use ``default`` for the default
         version. Is either a int type or a str type. Required.
        :type version: int or str
        :param body: Required.
        :type body: ~credytapi.models.UpdateProductVersionRequest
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
        **kwargs: Any,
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
        **kwargs: Any,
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
        body: Union[_models.UpdateProductVersionRequest, JSON, IO[bytes]],
        **kwargs: Any,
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
        :type body: ~credytapi.models.UpdateProductVersionRequest or JSON or IO[bytes]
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    @overload
    def simulate_usage(
        self,
        product_id: str,
        version: Union[int, str],
        body: _models.SimulateUsageRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
    ) -> _models.SimulateUsageResponse:
        """Simulate usage.

        Simulate usage calculation for a product by sending test usage events.

        :param product_id: Required.
        :type product_id: str
        :param version: Is either a int type or a str type. Required.
        :type version: int or str
        :param body: Required.
        :type body: ~credytapi.models.SimulateUsageRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: SimulateUsageResponse. The SimulateUsageResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.SimulateUsageResponse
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
        **kwargs: Any,
    ) -> _models.SimulateUsageResponse:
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
        :rtype: ~credytapi.models.SimulateUsageResponse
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
        **kwargs: Any,
    ) -> _models.SimulateUsageResponse:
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
        :rtype: ~credytapi.models.SimulateUsageResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def simulate_usage(
        self,
        product_id: str,
        version: Union[int, str],
        body: Union[_models.SimulateUsageRequest, JSON, IO[bytes]],
        **kwargs: Any,
    ) -> _models.SimulateUsageResponse:
        """Simulate usage.

        Simulate usage calculation for a product by sending test usage events.

        :param product_id: Required.
        :type product_id: str
        :param version: Is either a int type or a str type. Required.
        :type version: int or str
        :param body: Is one of the following types: SimulateUsageRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.SimulateUsageRequest or JSON or IO[bytes]
        :return: SimulateUsageResponse. The SimulateUsageResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.SimulateUsageResponse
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
        cls: ClsType[_models.SimulateUsageResponse] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.SimulateUsageResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_subscribers(
        self, product_id: str, *, offset: Optional[int] = None, limit: Optional[int] = None, **kwargs: Any
    ) -> _models.PageProductSubscriberResponse:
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
        :rtype: ~credytapi.models.PageProductSubscriberResponse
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

        cls: ClsType[_models.PageProductSubscriberResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.PageProductSubscriberResponse, response.json())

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
        self, body: _models.CreateCustomerRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateCustomerResponse:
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
    ) -> _models.CreateCustomerResponse:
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
    ) -> _models.CreateCustomerResponse:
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
        self, body: Union[_models.CreateCustomerRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.CreateCustomerResponse:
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
        cls: ClsType[_models.CreateCustomerResponse] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.CreateCustomerResponse, response.json())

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
        status: Optional[Union[str, _models.CustomerSubscriptionStatus]] = None,
        **kwargs: Any,
    ) -> _models.PageCustomerSummary:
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
        :rtype: ~credytapi.models.PageCustomerSummary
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

        cls: ClsType[_models.PageCustomerSummary] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.PageCustomerSummary, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get(self, customer_id: str, **kwargs: Any) -> _models.GetCustomerResponse:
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

        cls: ClsType[_models.GetCustomerResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.GetCustomerResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def update(
        self,
        customer_id: str,
        body: _models.UpdateCustomerRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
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
        self, customer_id: str, body: Union[_models.UpdateCustomerRequest, JSON, IO[bytes]], **kwargs: Any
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    @overload
    def create_subscription(
        self,
        customer_id: str,
        body: _models.CreateCustomerSubscription,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
    ) -> _models.CustomerSubscription:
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
    ) -> _models.CustomerSubscription:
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
    ) -> _models.CustomerSubscription:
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
        self, customer_id: str, body: Union[_models.CreateCustomerSubscription, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.CustomerSubscription:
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
        cls: ClsType[_models.CustomerSubscription] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.CustomerSubscription, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def update_subscription(
        self,
        customer_id: str,
        subscription_id: str,
        body: _models.UpdateCustomerSubscriptionRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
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
        **kwargs: Any,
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
        **kwargs: Any,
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
        body: Union[_models.UpdateCustomerSubscriptionRequest, JSON, IO[bytes]],
        **kwargs: Any,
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    @overload
    def update_subscription_product(
        self,
        customer_id: str,
        subscription_id: str,
        product_id: str,
        body: _models.UpdateCustomerSubscriptionProductRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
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
        **kwargs: Any,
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
        **kwargs: Any,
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
        body: Union[_models.UpdateCustomerSubscriptionProductRequest, JSON, IO[bytes]],
        **kwargs: Any,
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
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
        self, body: _models.InitiateTopUpRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.InitiateTopUpResponse:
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
    ) -> _models.InitiateTopUpResponse:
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
    ) -> _models.InitiateTopUpResponse:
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
        self, body: Union[_models.InitiateTopUpRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.InitiateTopUpResponse:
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
        cls: ClsType[_models.InitiateTopUpResponse] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.InitiateTopUpResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get(self, top_up_id: str, **kwargs: Any) -> _models.GetTopUpResponse:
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

        cls: ClsType[_models.GetTopUpResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.GetTopUpResponse, response.json())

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
    def send_usage(self, body: _models.UsageRequest, *, content_type: str = "application/json", **kwargs: Any) -> None:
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
        self, body: Union[_models.UsageRequest, JSON, IO[bytes]], **kwargs: Any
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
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
        **kwargs: Any,
    ) -> _models.PageListEventsItem:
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
        :rtype: ~credytapi.models.PageListEventsItem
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

        cls: ClsType[_models.PageListEventsItem] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.PageListEventsItem, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get(self, event_id: str, **kwargs: Any) -> _models.GetEventResponse:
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

        cls: ClsType[_models.GetEventResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.GetEventResponse, response.json())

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
        self, body: _models.CreateAccountRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateAccountResponse:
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
    ) -> _models.CreateAccountResponse:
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
    ) -> _models.CreateAccountResponse:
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
        self, body: Union[_models.CreateAccountRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.CreateAccountResponse:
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
        cls: ClsType[_models.CreateAccountResponse] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.CreateAccountResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def list(
        self,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        external_id: Optional[str] = None,
        **kwargs: Any,
    ) -> _models.PageConnectedAccount:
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
        :rtype: ~credytapi.models.PageConnectedAccount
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

        cls: ClsType[_models.PageConnectedAccount] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.PageConnectedAccount, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get(self, account_id: str, **kwargs: Any) -> _models.ConnectedAccount:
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

        cls: ClsType[_models.ConnectedAccount] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.ConnectedAccount, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_context(self, **kwargs: Any) -> _models.AccountContext:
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

        cls: ClsType[_models.AccountContext] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models.AccountContext, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore


class WalletsCustomerWalletOpsOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`customer_wallet_ops` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

    def get_customer_wallet(self, customer_id: str, **kwargs: Any) -> _models.GetWalletResponse:
        """Get a customer's wallet.

        Returns the available balances of the accounts in a customer's wallet.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :return: GetWalletResponse. The GetWalletResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.GetWalletResponse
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

        cls: ClsType[_models.GetWalletResponse] = kwargs.pop("cls", None)

        _request = build_wallets_customer_wallet_ops_get_customer_wallet_request(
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
            deserialized = _deserialize(_models.GetWalletResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_account(self, customer_id: str, account_id: str, **kwargs: Any) -> _models.GetAccountDetailsResponse:
        """Get a customer's wallet account.

        Returns the detailed balances of a specific account in a customer's wallet.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param account_id: The ID of the account in the wallet. Required.
        :type account_id: str
        :return: GetAccountDetailsResponse. The GetAccountDetailsResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.models.GetAccountDetailsResponse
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

        cls: ClsType[_models.GetAccountDetailsResponse] = kwargs.pop("cls", None)

        _request = build_wallets_customer_wallet_ops_get_account_request(
            customer_id=customer_id,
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
            deserialized = _deserialize(_models.GetAccountDetailsResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def create_adjustment(
        self,
        customer_id: str,
        body: _models.CreateAdjustmentRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
    ) -> _models.CreateAdjustmentResponse:
        """Create adjustment.

        Adjustments allow you to directly impact the balance of an account outside of normal usage
        processing.

        This might be necessary to reflect out-of-bound operations such as refunds, or if you operate a
        hybrid setup and collect funds outside of Credyt.

        Every adjustment must have a corresponding ``reason`` that influences how revenue is ultimately
        recognized.

        The adjustment ``transaction_id`` is used as an idempotency key to ensure safe retries.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Required.
        :type body: ~credytapi.models.CreateAdjustmentRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateAdjustmentResponse. The CreateAdjustmentResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.models.CreateAdjustmentResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_adjustment(
        self, customer_id: str, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateAdjustmentResponse:
        """Create adjustment.

        Adjustments allow you to directly impact the balance of an account outside of normal usage
        processing.

        This might be necessary to reflect out-of-bound operations such as refunds, or if you operate a
        hybrid setup and collect funds outside of Credyt.

        Every adjustment must have a corresponding ``reason`` that influences how revenue is ultimately
        recognized.

        The adjustment ``transaction_id`` is used as an idempotency key to ensure safe retries.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateAdjustmentResponse. The CreateAdjustmentResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.models.CreateAdjustmentResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_adjustment(
        self, customer_id: str, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateAdjustmentResponse:
        """Create adjustment.

        Adjustments allow you to directly impact the balance of an account outside of normal usage
        processing.

        This might be necessary to reflect out-of-bound operations such as refunds, or if you operate a
        hybrid setup and collect funds outside of Credyt.

        Every adjustment must have a corresponding ``reason`` that influences how revenue is ultimately
        recognized.

        The adjustment ``transaction_id`` is used as an idempotency key to ensure safe retries.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateAdjustmentResponse. The CreateAdjustmentResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.models.CreateAdjustmentResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create_adjustment(
        self, customer_id: str, body: Union[_models.CreateAdjustmentRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.CreateAdjustmentResponse:
        """Create adjustment.

        Adjustments allow you to directly impact the balance of an account outside of normal usage
        processing.

        This might be necessary to reflect out-of-bound operations such as refunds, or if you operate a
        hybrid setup and collect funds outside of Credyt.

        Every adjustment must have a corresponding ``reason`` that influences how revenue is ultimately
        recognized.

        The adjustment ``transaction_id`` is used as an idempotency key to ensure safe retries.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Is one of the following types: CreateAdjustmentRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.CreateAdjustmentRequest or JSON or IO[bytes]
        :return: CreateAdjustmentResponse. The CreateAdjustmentResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.models.CreateAdjustmentResponse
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
        cls: ClsType[_models.CreateAdjustmentResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_wallets_customer_wallet_ops_create_adjustment_request(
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.CreateAdjustmentResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_transaction(self, customer_id: str, transaction_id: str, **kwargs: Any) -> _models.GetTransactionResponse:
        """Get a wallet transaction.

        Returns the details of a wallet transaction.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param transaction_id: The ID of the transaction. Required.
        :type transaction_id: str
        :return: GetTransactionResponse. The GetTransactionResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.GetTransactionResponse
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

        cls: ClsType[_models.GetTransactionResponse] = kwargs.pop("cls", None)

        _request = build_wallets_customer_wallet_ops_get_transaction_request(
            customer_id=customer_id,
            transaction_id=transaction_id,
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
            deserialized = _deserialize(_models.GetTransactionResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def create_charge(
        self,
        customer_id: str,
        body: _models.CreateChargeRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
    ) -> _models.CreateChargeResponse:
        """Create a charge.

        Charges allow you to charge ad-hoc fees to an account outside of normal usage processing.

        The charge ``transaction_id`` is used as an idempotency key to ensure safe retries.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Required.
        :type body: ~credytapi.models.CreateChargeRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateChargeResponse. The CreateChargeResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateChargeResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_charge(
        self, customer_id: str, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateChargeResponse:
        """Create a charge.

        Charges allow you to charge ad-hoc fees to an account outside of normal usage processing.

        The charge ``transaction_id`` is used as an idempotency key to ensure safe retries.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateChargeResponse. The CreateChargeResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateChargeResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_charge(
        self, customer_id: str, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateChargeResponse:
        """Create a charge.

        Charges allow you to charge ad-hoc fees to an account outside of normal usage processing.

        The charge ``transaction_id`` is used as an idempotency key to ensure safe retries.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateChargeResponse. The CreateChargeResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateChargeResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create_charge(
        self, customer_id: str, body: Union[_models.CreateChargeRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.CreateChargeResponse:
        """Create a charge.

        Charges allow you to charge ad-hoc fees to an account outside of normal usage processing.

        The charge ``transaction_id`` is used as an idempotency key to ensure safe retries.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Is one of the following types: CreateChargeRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.CreateChargeRequest or JSON or IO[bytes]
        :return: CreateChargeResponse. The CreateChargeResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateChargeResponse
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
        cls: ClsType[_models.CreateChargeResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_wallets_customer_wallet_ops_create_charge_request(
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.CreateChargeResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_credit_grants(
        self,
        customer_id: str,
        account_id: str,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        purpose: Optional[str] = None,
        exclude_expired: Optional[bool] = None,
        effective_from: Optional[datetime.datetime] = None,
        effective_to: Optional[datetime.datetime] = None,
        expired_from: Optional[datetime.datetime] = None,
        expired_to: Optional[datetime.datetime] = None,
        **kwargs: Any,
    ) -> _models.PageCreditGrantItem:
        """Get credit grants for a wallet account.

        Returns credit grants associated with the customer's account.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param account_id: The ID of the account within the wallet. Required.
        :type account_id: str
        :keyword offset: The number of items to offset. Default value is None.
        :paramtype offset: int
        :keyword limit: The number of items to return. Default value is None.
        :paramtype limit: int
        :keyword purpose: The purpose of the credit grants to filter by. Default value is None.
        :paramtype purpose: str
        :keyword exclude_expired: The flag indicating whether to exclude expired credit grants from the
         results. Default value is None.
        :paramtype exclude_expired: bool
        :keyword effective_from: The UTC start date and time for filtering credit grants by effective
         date. Default value is None.
        :paramtype effective_from: ~datetime.datetime
        :keyword effective_to: The UTC end date and time for filtering credit grants by effective date.
         Default value is None.
        :paramtype effective_to: ~datetime.datetime
        :keyword expired_from: The UTC start date and time for filtering credit grants by expiry date.
         Default value is None.
        :paramtype expired_from: ~datetime.datetime
        :keyword expired_to: The UTC end date and time for filtering credit grants by expiry date.
         Default value is None.
        :paramtype expired_to: ~datetime.datetime
        :return: PageCreditGrantItem. The PageCreditGrantItem is compatible with MutableMapping
        :rtype: ~credytapi.models.PageCreditGrantItem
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

        cls: ClsType[_models.PageCreditGrantItem] = kwargs.pop("cls", None)

        _request = build_wallets_customer_wallet_ops_get_credit_grants_request(
            customer_id=customer_id,
            account_id=account_id,
            offset=offset,
            limit=limit,
            purpose=purpose,
            exclude_expired=exclude_expired,
            effective_from=effective_from,
            effective_to=effective_to,
            expired_from=expired_from,
            expired_to=expired_to,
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.PageCreditGrantItem, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore


class VendorsVendorsOpsOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`vendors_ops` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

    @overload
    def create_vendor(
        self, body: _models.CreateVendorRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateVendorResponse:
        """Create a vendor.

        Create a new vendor.

        :param body: Required.
        :type body: ~credytapi.models.CreateVendorRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateVendorResponse. The CreateVendorResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateVendorResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_vendor(
        self, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateVendorResponse:
        """Create a vendor.

        Create a new vendor.

        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateVendorResponse. The CreateVendorResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateVendorResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_vendor(
        self, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateVendorResponse:
        """Create a vendor.

        Create a new vendor.

        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateVendorResponse. The CreateVendorResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateVendorResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create_vendor(
        self, body: Union[_models.CreateVendorRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.CreateVendorResponse:
        """Create a vendor.

        Create a new vendor.

        :param body: Is one of the following types: CreateVendorRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.models.CreateVendorRequest or JSON or IO[bytes]
        :return: CreateVendorResponse. The CreateVendorResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.CreateVendorResponse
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
        cls: ClsType[_models.CreateVendorResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_vendors_vendors_ops_create_vendor_request(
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.CreateVendorResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def list_vendors(
        self,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        external_id: Optional[str] = None,
        **kwargs: Any,
    ) -> _models.PageVendorSummary:
        """List vendors.

        Returns a paged list of vendors.

        :keyword offset: The number of items to offset. Default value is None.
        :paramtype offset: int
        :keyword limit: The number of items to return. Default value is None.
        :paramtype limit: int
        :keyword external_id: The external ID of the vendor to search for. Default value is None.
        :paramtype external_id: str
        :return: PageVendorSummary. The PageVendorSummary is compatible with MutableMapping
        :rtype: ~credytapi.models.PageVendorSummary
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

        cls: ClsType[_models.PageVendorSummary] = kwargs.pop("cls", None)

        _request = build_vendors_vendors_ops_list_vendors_request(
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
            deserialized = _deserialize(_models.PageVendorSummary, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_vendor(self, vendor_id: str, **kwargs: Any) -> _models.VendorSummary:
        """Get a vendor's details.

        Returns a vendor's details.

        :param vendor_id: The ID of the vendor to retrieve. Required.
        :type vendor_id: str
        :return: VendorSummary. The VendorSummary is compatible with MutableMapping
        :rtype: ~credytapi.models.VendorSummary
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

        cls: ClsType[_models.VendorSummary] = kwargs.pop("cls", None)

        _request = build_vendors_vendors_ops_get_vendor_request(
            vendor_id=vendor_id,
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
            deserialized = _deserialize(_models.VendorSummary, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore


class WebhooksWebhooksOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~credytapi.CredytApiClient`'s
        :attr:`webhooks` attribute.
    """

    def __init__(self, *args, **kwargs) -> None:
        input_args = list(args)
        self._client: PipelineClient = input_args.pop(0) if input_args else kwargs.pop("client")
        self._config: CredytApiClientConfiguration = input_args.pop(0) if input_args else kwargs.pop("config")
        self._serialize: Serializer = input_args.pop(0) if input_args else kwargs.pop("serializer")
        self._deserialize: Deserializer = input_args.pop(0) if input_args else kwargs.pop("deserializer")

    @overload
    def create_webhook_destination(
        self, body: _models.CreateWebhookDestinationRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateWebhookDestinationResponse:
        """Create a webhook destination.

        Create a new webhook destination.

        :param body: Required.
        :type body: ~credytapi.models.CreateWebhookDestinationRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateWebhookDestinationResponse. The CreateWebhookDestinationResponse is compatible
         with MutableMapping
        :rtype: ~credytapi.models.CreateWebhookDestinationResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_webhook_destination(
        self, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateWebhookDestinationResponse:
        """Create a webhook destination.

        Create a new webhook destination.

        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateWebhookDestinationResponse. The CreateWebhookDestinationResponse is compatible
         with MutableMapping
        :rtype: ~credytapi.models.CreateWebhookDestinationResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_webhook_destination(
        self, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.CreateWebhookDestinationResponse:
        """Create a webhook destination.

        Create a new webhook destination.

        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateWebhookDestinationResponse. The CreateWebhookDestinationResponse is compatible
         with MutableMapping
        :rtype: ~credytapi.models.CreateWebhookDestinationResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create_webhook_destination(
        self, body: Union[_models.CreateWebhookDestinationRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.CreateWebhookDestinationResponse:
        """Create a webhook destination.

        Create a new webhook destination.

        :param body: Is one of the following types: CreateWebhookDestinationRequest, JSON, IO[bytes]
         Required.
        :type body: ~credytapi.models.CreateWebhookDestinationRequest or JSON or IO[bytes]
        :return: CreateWebhookDestinationResponse. The CreateWebhookDestinationResponse is compatible
         with MutableMapping
        :rtype: ~credytapi.models.CreateWebhookDestinationResponse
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
        cls: ClsType[_models.CreateWebhookDestinationResponse] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_webhooks_webhooks_create_webhook_destination_request(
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.CreateWebhookDestinationResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def list_webhook_destinations(
        self, *, enabled: Optional[bool] = None, connect: Optional[bool] = None, **kwargs: Any
    ) -> _models.ItemsWebhookDestinationWithoutSecret:
        """List webhook destinations.

        Returns a paged list of webhook destinations.

        :keyword enabled: Filter by webhook destination enabled status. Default value is None.
        :paramtype enabled: bool
        :keyword connect: Filter by connect status. Default value is None.
        :paramtype connect: bool
        :return: ItemsWebhookDestinationWithoutSecret. The ItemsWebhookDestinationWithoutSecret is
         compatible with MutableMapping
        :rtype: ~credytapi.models.ItemsWebhookDestinationWithoutSecret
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

        cls: ClsType[_models.ItemsWebhookDestinationWithoutSecret] = kwargs.pop("cls", None)

        _request = build_webhooks_webhooks_list_webhook_destinations_request(
            enabled=enabled,
            connect=connect,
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
            deserialized = _deserialize(_models.ItemsWebhookDestinationWithoutSecret, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_webhook_destination(self, webhook_id: str, **kwargs: Any) -> _models.WebhookDestination:
        """Get a webhook destination's details.

        Returns a webhook destination's details.

        :param webhook_id: The ID of the webhook destination to retrieve. Required.
        :type webhook_id: str
        :return: WebhookDestination. The WebhookDestination is compatible with MutableMapping
        :rtype: ~credytapi.models.WebhookDestination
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

        cls: ClsType[_models.WebhookDestination] = kwargs.pop("cls", None)

        _request = build_webhooks_webhooks_get_webhook_destination_request(
            webhook_id=webhook_id,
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
            deserialized = _deserialize(_models.WebhookDestination, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def update_webhook_destination(
        self,
        webhook_id: str,
        body: _models.UpdateWebhookDestinationRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
    ) -> _models.WebhookDestination:
        """Update a webhook destination.

        Update a webhook destination.

        :param webhook_id: The ID of the webhook destination to update. Required.
        :type webhook_id: str
        :param body: Required.
        :type body: ~credytapi.models.UpdateWebhookDestinationRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: WebhookDestination. The WebhookDestination is compatible with MutableMapping
        :rtype: ~credytapi.models.WebhookDestination
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def update_webhook_destination(
        self, webhook_id: str, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.WebhookDestination:
        """Update a webhook destination.

        Update a webhook destination.

        :param webhook_id: The ID of the webhook destination to update. Required.
        :type webhook_id: str
        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: WebhookDestination. The WebhookDestination is compatible with MutableMapping
        :rtype: ~credytapi.models.WebhookDestination
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def update_webhook_destination(
        self, webhook_id: str, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models.WebhookDestination:
        """Update a webhook destination.

        Update a webhook destination.

        :param webhook_id: The ID of the webhook destination to update. Required.
        :type webhook_id: str
        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: WebhookDestination. The WebhookDestination is compatible with MutableMapping
        :rtype: ~credytapi.models.WebhookDestination
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def update_webhook_destination(
        self, webhook_id: str, body: Union[_models.UpdateWebhookDestinationRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models.WebhookDestination:
        """Update a webhook destination.

        Update a webhook destination.

        :param webhook_id: The ID of the webhook destination to update. Required.
        :type webhook_id: str
        :param body: Is one of the following types: UpdateWebhookDestinationRequest, JSON, IO[bytes]
         Required.
        :type body: ~credytapi.models.UpdateWebhookDestinationRequest or JSON or IO[bytes]
        :return: WebhookDestination. The WebhookDestination is compatible with MutableMapping
        :rtype: ~credytapi.models.WebhookDestination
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
        cls: ClsType[_models.WebhookDestination] = kwargs.pop("cls", None)

        content_type = content_type or "application/json"
        _content = None
        if isinstance(body, (IOBase, bytes)):
            _content = body
        else:
            _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_webhooks_webhooks_update_webhook_destination_request(
            webhook_id=webhook_id,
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models.WebhookDestination, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def delete_webhook_destination(  # pylint: disable=inconsistent-return-statements
        self, webhook_id: str, **kwargs: Any
    ) -> None:
        """Delete a webhook destination.

        Delete a webhook destination.

        :param webhook_id: The ID of the webhook destination to delete. Required.
        :type webhook_id: str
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

        _request = build_webhooks_webhooks_delete_webhook_destination_request(
            webhook_id=webhook_id,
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
                error = _failsafe_deserialize(_models.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    def test_webhook_destination(
        self, webhook_id: str, topic: str, body: Any, **kwargs: Any
    ) -> _models.TestWebhookResponse:
        """Test a webhook destination.

        Test a webhook destination.

        :param webhook_id: The ID of the webhook destination to test. Required.
        :type webhook_id: str
        :param topic: The event topic to simulate. Required.
        :type topic: str
        :param body: Required.
        :type body: any
        :return: TestWebhookResponse. The TestWebhookResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.TestWebhookResponse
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

        content_type: str = kwargs.pop("content_type", _headers.pop("Content-Type", "application/json"))
        cls: ClsType[_models.TestWebhookResponse] = kwargs.pop("cls", None)

        _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_webhooks_webhooks_test_webhook_destination_request(
            webhook_id=webhook_id,
            topic=topic,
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

        if response.status_code not in [202]:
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
            deserialized = _deserialize(_models.TestWebhookResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def test_connected_webhook_destination(
        self, webhook_id: str, topic: str, connected_account_id: str, body: Any, **kwargs: Any
    ) -> _models.TestWebhookResponse:
        """Test a connected account webhook destination.

        Test a webhook destination for a connected account.

        :param webhook_id: The ID of the webhook destination to test. Required.
        :type webhook_id: str
        :param topic: The event topic to simulate. Required.
        :type topic: str
        :param connected_account_id: The ID of the connected account. Required.
        :type connected_account_id: str
        :param body: Required.
        :type body: any
        :return: TestWebhookResponse. The TestWebhookResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.TestWebhookResponse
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

        content_type: str = kwargs.pop("content_type", _headers.pop("Content-Type", "application/json"))
        cls: ClsType[_models.TestWebhookResponse] = kwargs.pop("cls", None)

        _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_webhooks_webhooks_test_connected_webhook_destination_request(
            webhook_id=webhook_id,
            topic=topic,
            connected_account_id=connected_account_id,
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

        if response.status_code not in [202]:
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
            deserialized = _deserialize(_models.TestWebhookResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def test_webhook_destinations(self, topic: str, body: Any, **kwargs: Any) -> _models.TestWebhookResponse:
        """Test webhook destinations.

        Test webhook destinations.

        :param topic: The event topic to simulate. Required.
        :type topic: str
        :param body: Required.
        :type body: any
        :return: TestWebhookResponse. The TestWebhookResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.TestWebhookResponse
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

        content_type: str = kwargs.pop("content_type", _headers.pop("Content-Type", "application/json"))
        cls: ClsType[_models.TestWebhookResponse] = kwargs.pop("cls", None)

        _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_webhooks_webhooks_test_webhook_destinations_request(
            topic=topic,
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

        if response.status_code not in [202]:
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
            deserialized = _deserialize(_models.TestWebhookResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def test_connected_webhook_destinations(
        self, topic: str, connected_account_id: str, body: Any, **kwargs: Any
    ) -> _models.TestWebhookResponse:
        """Test connected account webhook destinations.

        Test webhook destinations for a connected account.

        :param topic: The event topic to simulate. Required.
        :type topic: str
        :param connected_account_id: The ID of the connected account. Required.
        :type connected_account_id: str
        :param body: Required.
        :type body: any
        :return: TestWebhookResponse. The TestWebhookResponse is compatible with MutableMapping
        :rtype: ~credytapi.models.TestWebhookResponse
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

        content_type: str = kwargs.pop("content_type", _headers.pop("Content-Type", "application/json"))
        cls: ClsType[_models.TestWebhookResponse] = kwargs.pop("cls", None)

        _content = json.dumps(body, cls=SdkJSONEncoder, exclude_readonly=True)  # type: ignore

        _request = build_webhooks_webhooks_test_connected_webhook_destinations_request(
            topic=topic,
            connected_account_id=connected_account_id,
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

        if response.status_code not in [202]:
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
            deserialized = _deserialize(_models.TestWebhookResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def list_events(
        self,
        *,
        limit: Optional[int] = None,
        next: Optional[str] = None,
        prev: Optional[str] = None,
        destination_id: Optional[str] = None,
        status: Optional[Union[str, _models.WebhookEventStatus]] = None,
        time_gte: Optional[datetime.datetime] = None,
        time_lte: Optional[datetime.datetime] = None,
        **kwargs: Any,
    ) -> _models.CursorPageWebhookEventListItem:
        """List webhook events.

        List webhook events with filtering and cursor-based pagination.

        :keyword limit: The maximum number of items to return. Default value is None.
        :paramtype limit: int
        :keyword next: Cursor for the next page of results. Default value is None.
        :paramtype next: str
        :keyword prev: Cursor for the previous page of results. Default value is None.
        :paramtype prev: str
        :keyword destination_id: Filter events by destination ID(s). Provide comma-separated values for
         multiple destinations. Default value is None.
        :paramtype destination_id: str
        :keyword status: Filter events by delivery status. Known values are: "Success" and "Failed".
         Default value is None.
        :paramtype status: str or ~credytapi.models.WebhookEventStatus
        :keyword time_gte: Filter events with time >= value (ISO 8601 format). Default value is None.
        :paramtype time_gte: ~datetime.datetime
        :keyword time_lte: Filter events with time <= value (ISO 8601 format). Default value is None.
        :paramtype time_lte: ~datetime.datetime
        :return: CursorPageWebhookEventListItem. The CursorPageWebhookEventListItem is compatible with
         MutableMapping
        :rtype: ~credytapi.models.CursorPageWebhookEventListItem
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

        cls: ClsType[_models.CursorPageWebhookEventListItem] = kwargs.pop("cls", None)

        _request = build_webhooks_webhooks_list_events_request(
            limit=limit,
            next=next,
            prev=prev,
            destination_id=destination_id,
            status=status,
            time_gte=time_gte,
            time_lte=time_lte,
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
            deserialized = _deserialize(_models.CursorPageWebhookEventListItem, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore
