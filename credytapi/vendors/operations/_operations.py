# coding=utf-8
from collections.abc import MutableMapping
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
        self, body: _models1.CreateVendorRequest, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateVendorResponse:
        """Create a vendor.

        Create a new vendor.

        :param body: Required.
        :type body: ~credytapi.vendors.models.CreateVendorRequest
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateVendorResponse. The CreateVendorResponse is compatible with MutableMapping
        :rtype: ~credytapi.vendors.models.CreateVendorResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_vendor(
        self, body: JSON, *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateVendorResponse:
        """Create a vendor.

        Create a new vendor.

        :param body: Required.
        :type body: JSON
        :keyword content_type: Body Parameter content-type. Content type parameter for JSON body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateVendorResponse. The CreateVendorResponse is compatible with MutableMapping
        :rtype: ~credytapi.vendors.models.CreateVendorResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    @overload
    def create_vendor(
        self, body: IO[bytes], *, content_type: str = "application/json", **kwargs: Any
    ) -> _models1.CreateVendorResponse:
        """Create a vendor.

        Create a new vendor.

        :param body: Required.
        :type body: IO[bytes]
        :keyword content_type: Body Parameter content-type. Content type parameter for binary body.
         Default value is "application/json".
        :paramtype content_type: str
        :return: CreateVendorResponse. The CreateVendorResponse is compatible with MutableMapping
        :rtype: ~credytapi.vendors.models.CreateVendorResponse
        :raises ~corehttp.exceptions.HttpResponseError:
        """

    def create_vendor(
        self, body: Union[_models1.CreateVendorRequest, JSON, IO[bytes]], **kwargs: Any
    ) -> _models1.CreateVendorResponse:
        """Create a vendor.

        Create a new vendor.

        :param body: Is one of the following types: CreateVendorRequest, JSON, IO[bytes] Required.
        :type body: ~credytapi.vendors.models.CreateVendorRequest or JSON or IO[bytes]
        :return: CreateVendorResponse. The CreateVendorResponse is compatible with MutableMapping
        :rtype: ~credytapi.vendors.models.CreateVendorResponse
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
        cls: ClsType[_models1.CreateVendorResponse] = kwargs.pop("cls", None)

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
                error = _failsafe_deserialize(_models2.ProblemDetails, response)
            elif response.status_code == 422:
                error = _failsafe_deserialize(_models2.ValidationProblem, response)
            raise HttpResponseError(response=response, model=error)

        if _stream:
            deserialized = response.iter_bytes() if _decompress else response.iter_raw()
        else:
            deserialized = _deserialize(_models1.CreateVendorResponse, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def list_vendors(
        self,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        external_id: Optional[str] = None,
        **kwargs: Any
    ) -> _credyt_shared_models5.PageVendorSummary:
        """List vendors.

        Returns a paged list of vendors.

        :keyword offset: The number of items to offset. Default value is None.
        :paramtype offset: int
        :keyword limit: The number of items to return. Default value is None.
        :paramtype limit: int
        :keyword external_id: The external ID of the vendor to search for. Default value is None.
        :paramtype external_id: str
        :return: PageVendorSummary. The PageVendorSummary is compatible with MutableMapping
        :rtype: ~credyt.shared.models.PageVendorSummary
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

        cls: ClsType[_credyt_shared_models5.PageVendorSummary] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_credyt_shared_models5.PageVendorSummary, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore

    def get_vendor(self, vendor_id: str, **kwargs: Any) -> _models1.VendorSummary:
        """Get a vendor's details.

        Returns a vendor's details.

        :param vendor_id: The ID of the vendor to retrieve. Required.
        :type vendor_id: str
        :return: VendorSummary. The VendorSummary is compatible with MutableMapping
        :rtype: ~credytapi.vendors.models.VendorSummary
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

        cls: ClsType[_models1.VendorSummary] = kwargs.pop("cls", None)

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
            deserialized = _deserialize(_models1.VendorSummary, response.json())

        if cls:
            return cls(pipeline_response, deserialized, {})  # type: ignore

        return deserialized  # type: ignore
