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
from ... import models as _models2
from ....credyt.shared import models as _credyt_shared_models5
from ..._configuration import CredytApiClientConfiguration
from ..._utils.model_base import SdkJSONEncoder, _deserialize, _failsafe_deserialize
from ..._utils.serialization import Deserializer, Serializer

JSON = MutableMapping[str, Any]
T = TypeVar("T")
ClsType = Optional[Callable[[PipelineResponse[HttpRequest, HttpResponse], T, dict[str, Any]], Any]]
List = list

_SERIALIZER = Serializer()
_SERIALIZER.client_side_validation = False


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
    **kwargs: Any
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

    def get_customer_wallet(self, customer_id: str, **kwargs: Any) -> _models1.GetWalletResponse:
        """Get a customer's wallet.

        Returns the available balances of the accounts in a customer's wallet.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :return: GetWalletResponse. The GetWalletResponse is compatible with MutableMapping
        :rtype: ~credytapi.wallets.models.GetWalletResponse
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

        cls: ClsType[_models1.GetWalletResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models1.GetWalletResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_account(self, customer_id: str, account_id: str, **kwargs: Any) -> _models1.GetAccountDetailsResponse:
        """Get a customer's wallet account.

        Returns the detailed balances of a specific account in a customer's wallet.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param account_id: The ID of the account in the wallet. Required.
        :type account_id: str
        :return: GetAccountDetailsResponse. The GetAccountDetailsResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.wallets.models.GetAccountDetailsResponse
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

        cls: ClsType[_models1.GetAccountDetailsResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models1.GetAccountDetailsResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def create_adjustment(
        self,
        customer_id: str,
        body: _models1.CreateAdjustmentRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> _models1.CreateAdjustmentResponse:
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
        :type body: ~credytapi.wallets.models.CreateAdjustmentRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateAdjustmentResponse. The CreateAdjustmentResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.wallets.models.CreateAdjustmentResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_adjustment(
        self, customer_id: str, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateAdjustmentResponse:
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
        :rtype: ~credytapi.wallets.models.CreateAdjustmentResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_adjustment(
        self, customer_id: str, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateAdjustmentResponse:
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
        :rtype: ~credytapi.wallets.models.CreateAdjustmentResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create_adjustment(
        self, customer_id: str, body: Union[_models1.CreateAdjustmentRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models1.CreateAdjustmentResponse:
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
        :type body: ~credytapi.wallets.models.CreateAdjustmentRequest or JSON or IO[bytes]
        :return: CreateAdjustmentResponse. The CreateAdjustmentResponse is compatible with
         MutableMapping
        :rtype: ~credytapi.wallets.models.CreateAdjustmentResponse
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
        cls: ClsType[_models1.CreateAdjustmentResponse] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models2.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models2.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.CreateAdjustmentResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_transaction(self, customer_id: str, transaction_id: str, **kwargs: Any) -> _models1.GetTransactionResponse:
        """Get a wallet transaction.

        Returns the details of a wallet transaction.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param transaction_id: The ID of the transaction. Required.
        :type transaction_id: str
        :return: GetTransactionResponse. The GetTransactionResponse is compatible with MutableMapping
        :rtype: ~credytapi.wallets.models.GetTransactionResponse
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

        cls: ClsType[_models1.GetTransactionResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models1.GetTransactionResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def create_charge(
        self,
        customer_id: str,
        body: _models1.CreateChargeRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any
    ) -> _models1.CreateChargeResponse:
        """Create a charge.

        Charges allow you to charge ad-hoc fees to an account outside of normal usage processing.

        The charge ``transaction_id`` is used as an idempotency key to ensure safe retries.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Required.
        :type body: ~credytapi.wallets.models.CreateChargeRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateChargeResponse. The CreateChargeResponse is compatible with MutableMapping
        :rtype: ~credytapi.wallets.models.CreateChargeResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_charge(
        self, customer_id: str, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateChargeResponse:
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
        :rtype: ~credytapi.wallets.models.CreateChargeResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_charge(
        self, customer_id: str, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateChargeResponse:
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
        :rtype: ~credytapi.wallets.models.CreateChargeResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create_charge(
        self, customer_id: str, body: Union[_models1.CreateChargeRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models1.CreateChargeResponse:
        """Create a charge.

        Charges allow you to charge ad-hoc fees to an account outside of normal usage processing.

        The charge ``transaction_id`` is used as an idempotency key to ensure safe retries.

        :param customer_id: The ID of the customer. Required.
        :type customer_id: str
        :param body: Is one of the following types: CreateChargeRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.wallets.models.CreateChargeRequest or JSON or IO[bytes]
        :return: CreateChargeResponse. The CreateChargeResponse is compatible with MutableMapping
        :rtype: ~credytapi.wallets.models.CreateChargeResponse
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
        cls: ClsType[_models1.CreateChargeResponse] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models2.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models2.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.CreateChargeResponse, response.json())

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
        **kwargs: Any
    ) -> _credyt_shared_models5.PageCreditGrantItem:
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
        :rtype: ~credyt.shared.models.PageCreditGrantItem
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

        cls: ClsType[_credyt_shared_models5.PageCreditGrantItem] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models2.ProblemDetails, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_credyt_shared_models5.PageCreditGrantItem, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore
