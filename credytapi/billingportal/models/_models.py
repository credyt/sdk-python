# coding=utf-8
# pylint: disable=useless-super-delegation

import datetime
from typing import Any, Mapping, overload

from ..._utils.model_base import Model as _Model, rest_field


class CreateSessionRequest(_Model):
    """The session creation parameters.

    :ivar customer_id: Required.
    :vartype customer_id: str
    :ivar return_url: The URL the customer is redirected to when returning to your site from the
     billing portal. Required.
    :vartype return_url: str
    :ivar failure_url: The URL the customer is redirected to when a failure occurs. Required.
    :vartype failure_url: str
    """

    customer_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Required."""
    return_url: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The URL the customer is redirected to when returning to your site from the billing portal.
     Required."""
    failure_url: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The URL the customer is redirected to when a failure occurs. Required."""

    @overload
    def __init__(
        self,
        *,
        customer_id: str,
        return_url: str,
        failure_url: str,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateSessionResponse(_Model):
    """The billing portal session details.

    :ivar redirect_url: The authenticated billing portal URL for the customer. Required.
    :vartype redirect_url: str
    :ivar expires_at: The UTC date and time that the portal session expires. Required.
    :vartype expires_at: ~datetime.datetime
    """

    redirect_url: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The authenticated billing portal URL for the customer. Required."""
    expires_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time that the portal session expires. Required."""

    @overload
    def __init__(
        self,
        *,
        redirect_url: str,
        expires_at: datetime.datetime,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
