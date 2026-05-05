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
from ... import models as _models2
from ....credyt.shared import models as _credyt_shared_models5
from ....credyt.shared.webhooks import models as _credyt_shared_webhooks_models6
from ..._configuration import CredytApiClientConfiguration
from ..._utils.model_base import SdkJSONEncoder, _deserialize, _failsafe_deserialize
from ..._utils.serialization import Deserializer, Serializer

JSON = MutableMapping[str, Any]
T = TypeVar("T")
ClsType = Optional[Callable[[PipelineResponse[HttpRequest, HttpResponse], T, dict[str, Any]], Any]]
List = list

_SERIALIZER = Serializer()
_SERIALIZER.client_side_validation = False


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
    status: Optional[Union[str, _credyt_shared_webhooks_models6.WebhookEventStatus]] = None,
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
        self,
        body: _credyt_shared_webhooks_models6.CreateWebhookDestinationRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
    ) -> _credyt_shared_webhooks_models6.CreateWebhookDestinationResponse:
        """Create a webhook destination.

        Create a new webhook destination.

        :param body: Required.
        :type body: ~credyt.shared.webhooks.models.CreateWebhookDestinationRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateWebhookDestinationResponse. The CreateWebhookDestinationResponse is compatible
         with MutableMapping
        :rtype: ~credyt.shared.webhooks.models.CreateWebhookDestinationResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_webhook_destination(
        self, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _credyt_shared_webhooks_models6.CreateWebhookDestinationResponse:
        """Create a webhook destination.

        Create a new webhook destination.

        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateWebhookDestinationResponse. The CreateWebhookDestinationResponse is compatible
         with MutableMapping
        :rtype: ~credyt.shared.webhooks.models.CreateWebhookDestinationResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_webhook_destination(
        self, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _credyt_shared_webhooks_models6.CreateWebhookDestinationResponse:
        """Create a webhook destination.

        Create a new webhook destination.

        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateWebhookDestinationResponse. The CreateWebhookDestinationResponse is compatible
         with MutableMapping
        :rtype: ~credyt.shared.webhooks.models.CreateWebhookDestinationResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create_webhook_destination(
        self,
        body: Union[_credyt_shared_webhooks_models6.CreateWebhookDestinationRequest, JSON, IO[bytes]],
        **kwargs: Any,
    ) -> _credyt_shared_webhooks_models6.CreateWebhookDestinationResponse:
        """Create a webhook destination.

        Create a new webhook destination.

        :param body: Is one of the following types: CreateWebhookDestinationRequest, JSON, IO[bytes]
         Required.
        :type body: ~credyt.shared.webhooks.models.CreateWebhookDestinationRequest or JSON or IO[bytes]
        :return: CreateWebhookDestinationResponse. The CreateWebhookDestinationResponse is compatible
         with MutableMapping
        :rtype: ~credyt.shared.webhooks.models.CreateWebhookDestinationResponse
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
        cls: ClsType[_credyt_shared_webhooks_models6.CreateWebhookDestinationResponse] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models2.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models2.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(
                _credyt_shared_webhooks_models6.CreateWebhookDestinationResponse, response.json()
            )

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def list_webhook_destinations(
        self, *, enabled: Optional[bool] = None, connect: Optional[bool] = None, **kwargs: Any
    ) -> _credyt_shared_models5.ItemsWebhookDestinationWithoutSecret:
        """List webhook destinations.

        Returns a paged list of webhook destinations.

        :keyword enabled: Filter by webhook destination enabled status. Default value is None.
        :paramtype enabled: bool
        :keyword connect: Filter by connect status. Default value is None.
        :paramtype connect: bool
        :return: ItemsWebhookDestinationWithoutSecret. The ItemsWebhookDestinationWithoutSecret is
         compatible with MutableMapping
        :rtype: ~credyt.shared.models.ItemsWebhookDestinationWithoutSecret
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

        cls: ClsType[_credyt_shared_models5.ItemsWebhookDestinationWithoutSecret] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_credyt_shared_models5.ItemsWebhookDestinationWithoutSecret, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_webhook_destination(
        self, webhook_id: str, **kwargs: Any
    ) -> _credyt_shared_webhooks_models6.WebhookDestination:
        """Get a webhook destination's details.

        Returns a webhook destination's details.

        :param webhook_id: The ID of the webhook destination to retrieve. Required.
        :type webhook_id: str
        :return: WebhookDestination. The WebhookDestination is compatible with MutableMapping
        :rtype: ~credyt.shared.webhooks.models.WebhookDestination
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

        cls: ClsType[_credyt_shared_webhooks_models6.WebhookDestination] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_credyt_shared_webhooks_models6.WebhookDestination, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    @overload
    def update_webhook_destination(
        self,
        webhook_id: str,
        body: _credyt_shared_webhooks_models6.UpdateWebhookDestinationRequest,
        *,
        content_type: str = "application/json",
        **kwargs: Any,
    ) -> _credyt_shared_webhooks_models6.WebhookDestination:
        """Update a webhook destination.

        Update a webhook destination.

        :param webhook_id: The ID of the webhook destination to update. Required.
        :type webhook_id: str
        :param body: Required.
        :type body: ~credyt.shared.webhooks.models.UpdateWebhookDestinationRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: WebhookDestination. The WebhookDestination is compatible with MutableMapping
        :rtype: ~credyt.shared.webhooks.models.WebhookDestination
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def update_webhook_destination(
        self, webhook_id: str, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _credyt_shared_webhooks_models6.WebhookDestination:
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
        :rtype: ~credyt.shared.webhooks.models.WebhookDestination
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def update_webhook_destination(
        self, webhook_id: str, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _credyt_shared_webhooks_models6.WebhookDestination:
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
        :rtype: ~credyt.shared.webhooks.models.WebhookDestination
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def update_webhook_destination(
        self,
        webhook_id: str,
        body: Union[_credyt_shared_webhooks_models6.UpdateWebhookDestinationRequest, JSON, IO[bytes]],
        **kwargs: Any,
    ) -> _credyt_shared_webhooks_models6.WebhookDestination:
        """Update a webhook destination.

        Update a webhook destination.

        :param webhook_id: The ID of the webhook destination to update. Required.
        :type webhook_id: str
        :param body: Is one of the following types: UpdateWebhookDestinationRequest, JSON, IO[bytes]
         Required.
        :type body: ~credyt.shared.webhooks.models.UpdateWebhookDestinationRequest or JSON or IO[bytes]
        :return: WebhookDestination. The WebhookDestination is compatible with MutableMapping
        :rtype: ~credyt.shared.webhooks.models.WebhookDestination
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
        cls: ClsType[_credyt_shared_webhooks_models6.WebhookDestination] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models2.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models2.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_credyt_shared_webhooks_models6.WebhookDestination, response.json())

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
                error = _failsafe_deserialize(_models2.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models2.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if cls:
            return cls(pipeline_response, None, {})  # type: ignore

    def test_webhook_destination(
        self, webhook_id: str, topic: str, body: Any, **kwargs: Any
    ) -> _models1.TestWebhookResponse:
        """Test a webhook destination.

        Test a webhook destination.

        :param webhook_id: The ID of the webhook destination to test. Required.
        :type webhook_id: str
        :param topic: The event topic to simulate. Required.
        :type topic: str
        :param body: Required.
        :type body: any
        :return: TestWebhookResponse. The TestWebhookResponse is compatible with MutableMapping
        :rtype: ~credytapi.webhooks.models.TestWebhookResponse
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
        cls: ClsType[_models1.TestWebhookResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models1.TestWebhookResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def test_connected_webhook_destination(
        self, webhook_id: str, topic: str, connected_account_id: str, body: Any, **kwargs: Any
    ) -> _models1.TestWebhookResponse:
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
        :rtype: ~credytapi.webhooks.models.TestWebhookResponse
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
        cls: ClsType[_models1.TestWebhookResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models1.TestWebhookResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def test_webhook_destinations(self, topic: str, body: Any, **kwargs: Any) -> _models1.TestWebhookResponse:
        """Test webhook destinations.

        Test webhook destinations.

        :param topic: The event topic to simulate. Required.
        :type topic: str
        :param body: Required.
        :type body: any
        :return: TestWebhookResponse. The TestWebhookResponse is compatible with MutableMapping
        :rtype: ~credytapi.webhooks.models.TestWebhookResponse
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
        cls: ClsType[_models1.TestWebhookResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models1.TestWebhookResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def test_connected_webhook_destinations(
        self, topic: str, connected_account_id: str, body: Any, **kwargs: Any
    ) -> _models1.TestWebhookResponse:
        """Test connected account webhook destinations.

        Test webhook destinations for a connected account.

        :param topic: The event topic to simulate. Required.
        :type topic: str
        :param connected_account_id: The ID of the connected account. Required.
        :type connected_account_id: str
        :param body: Required.
        :type body: any
        :return: TestWebhookResponse. The TestWebhookResponse is compatible with MutableMapping
        :rtype: ~credytapi.webhooks.models.TestWebhookResponse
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
        cls: ClsType[_models1.TestWebhookResponse] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models1.TestWebhookResponse, response.json())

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
        status: Optional[Union[str, _credyt_shared_webhooks_models6.WebhookEventStatus]] = None,
        time_gte: Optional[datetime.datetime] = None,
        time_lte: Optional[datetime.datetime] = None,
        **kwargs: Any,
    ) -> _credyt_shared_models5.CursorPageWebhookEventListItem:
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
        :paramtype status: str or ~credyt.shared.webhooks.models.WebhookEventStatus
        :keyword time_gte: Filter events with time >= value (ISO 8601 format). Default value is None.
        :paramtype time_gte: ~datetime.datetime
        :keyword time_lte: Filter events with time <= value (ISO 8601 format). Default value is None.
        :paramtype time_lte: ~datetime.datetime
        :return: CursorPageWebhookEventListItem. The CursorPageWebhookEventListItem is compatible with
         MutableMapping
        :rtype: ~credyt.shared.models.CursorPageWebhookEventListItem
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

        cls: ClsType[_credyt_shared_models5.CursorPageWebhookEventListItem] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_credyt_shared_models5.CursorPageWebhookEventListItem, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore
