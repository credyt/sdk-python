# coding=utf-8
# pylint: disable=useless-super-delegation

import datetime
from typing import Any, Mapping, Optional, overload

from ..._utils.model_base import Model as _Model, rest_field


class CreateVendorRequest(_Model):
    """CreateVendorRequest.

    :ivar name: The name of the vendor. Required.
    :vartype name: str
    :ivar external_id: Your external identifier for the vendor. Must be unique across all vendors.
    :vartype external_id: str
    """

    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the vendor. Required."""
    external_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your external identifier for the vendor. Must be unique across all vendors."""

    @overload
    def __init__(
        self,
        *,
        name: str,
        external_id: Optional[str] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateVendorResponse(_Model):
    """CreateVendorResponse.

    :ivar id: The unique Credyt identifier for the vendor. Required.
    :vartype id: str
    :ivar created_at: The date and time the vendor was created. Required.
    :vartype created_at: ~datetime.datetime
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique Credyt identifier for the vendor. Required."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date and time the vendor was created. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        created_at: datetime.datetime,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class VendorSummary(_Model):
    """Represents a vendor.

    :ivar id: The unique Credyt identifier for the vendor. Required.
    :vartype id: str
    :ivar external_id: Your external identifier for the vendor.
    :vartype external_id: str
    :ivar name: The name of the vendor. Required.
    :vartype name: str
    :ivar created_at: The date and time the vendor was created. Required.
    :vartype created_at: ~datetime.datetime
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique Credyt identifier for the vendor. Required."""
    external_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your external identifier for the vendor."""
    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the vendor. Required."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date and time the vendor was created. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        name: str,
        created_at: datetime.datetime,
        external_id: Optional[str] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
