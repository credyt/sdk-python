# coding=utf-8
# pylint: disable=useless-super-delegation

import datetime
from typing import Any, Mapping, Optional, overload

from .....credytapi._utils.model_base import Model as _Model, rest_field


class CreateWebhookDestinationRequest(_Model):
    """Request to create a new webhook destination.

    :ivar url: The webhook endpoint URL. Required.
    :vartype url: str
    :ivar topics: List of event types (topics) to subscribe to. Use ["*"] for catch-all (default),
     or specify individual event types.
    :vartype topics: list[str]
    :ivar connect: Whether this endpoint should receive events from connected accounts (true) or
     the platform account (false). Defaults to false.
    :vartype connect: bool
    """

    url: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The webhook endpoint URL. Required."""
    topics: Optional[list[str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """List of event types (topics) to subscribe to. Use [\"*\"] for catch-all (default), or specify
     individual event types."""
    connect: Optional[bool] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Whether this endpoint should receive events from connected accounts (true) or the platform
     account (false). Defaults to false."""

    @overload
    def __init__(
        self,
        *,
        url: str,
        topics: Optional[list[str]] = None,
        connect: Optional[bool] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateWebhookDestinationResponse(_Model):
    """Response when creating a webhook destination.

    :ivar id: The unique identifier for the webhook destination. Required.
    :vartype id: str
    :ivar secret: The signing secret for verifying webhook requests. Store this securely - it won't
     be retrievable again. Required.
    :vartype secret: str
    :ivar created_at: The date and time the webhook destination was created. Required.
    :vartype created_at: ~datetime.datetime
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier for the webhook destination. Required."""
    secret: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The signing secret for verifying webhook requests. Store this securely - it won't be
     retrievable again. Required."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date and time the webhook destination was created. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        secret: str,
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


class UpdateWebhookDestinationRequest(_Model):
    """Request to update a webhook destination.

    :ivar url: The webhook endpoint URL.
    :vartype url: str
    :ivar topics: List of event types (topics) to subscribe to. Use ["*"] for catch-all, or specify
     individual event types.
    :vartype topics: list[str]
    :ivar enabled: Whether the webhook destination is currently enabled.
    :vartype enabled: bool
    """

    url: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The webhook endpoint URL."""
    topics: Optional[list[str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """List of event types (topics) to subscribe to. Use [\"*\"] for catch-all, or specify individual
     event types."""
    enabled: Optional[bool] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Whether the webhook destination is currently enabled."""

    @overload
    def __init__(
        self,
        *,
        url: Optional[str] = None,
        topics: Optional[list[str]] = None,
        enabled: Optional[bool] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class WebhookDestinationWithoutSecret(_Model):
    """Represents a webhook destination.

    :ivar id: The unique identifier for the webhook destination. Required.
    :vartype id: str
    :ivar url: The webhook endpoint URL. Required.
    :vartype url: str
    :ivar topics: List of event types (topics) to subscribe to. Use ["*"] for catch-all, or specify
     individual event types like ["customer.created", "transaction.completed"]. Required.
    :vartype topics: list[str]
    :ivar connect: Whether this endpoint should receive events from connected accounts (true) or
     the platform account (false). Required.
    :vartype connect: bool
    :ivar enabled: Whether the webhook destination is currently enabled. Required.
    :vartype enabled: bool
    :ivar created_at: The date and time the webhook destination was created. Required.
    :vartype created_at: ~datetime.datetime
    :ivar updated_at: The date and time the webhook destination was last updated. Required.
    :vartype updated_at: ~datetime.datetime
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier for the webhook destination. Required."""
    url: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The webhook endpoint URL. Required."""
    topics: list[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """List of event types (topics) to subscribe to. Use [\"*\"] for catch-all, or specify individual
     event types like [\"customer.created\", \"transaction.completed\"]. Required."""
    connect: bool = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Whether this endpoint should receive events from connected accounts (true) or the platform
     account (false). Required."""
    enabled: bool = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Whether the webhook destination is currently enabled. Required."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date and time the webhook destination was created. Required."""
    updated_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date and time the webhook destination was last updated. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        url: str,
        topics: list[str],
        connect: bool,
        enabled: bool,
        created_at: datetime.datetime,
        updated_at: datetime.datetime,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class WebhookDestination(WebhookDestinationWithoutSecret):
    """Represents a webhook destination.

    :ivar id: The unique identifier for the webhook destination. Required.
    :vartype id: str
    :ivar url: The webhook endpoint URL. Required.
    :vartype url: str
    :ivar topics: List of event types (topics) to subscribe to. Use ["*"] for catch-all, or specify
     individual event types like ["customer.created", "transaction.completed"]. Required.
    :vartype topics: list[str]
    :ivar connect: Whether this endpoint should receive events from connected accounts (true) or
     the platform account (false). Required.
    :vartype connect: bool
    :ivar enabled: Whether the webhook destination is currently enabled. Required.
    :vartype enabled: bool
    :ivar created_at: The date and time the webhook destination was created. Required.
    :vartype created_at: ~datetime.datetime
    :ivar updated_at: The date and time the webhook destination was last updated. Required.
    :vartype updated_at: ~datetime.datetime
    :ivar secret: The signing secret for verifying webhook requests. Used to validate that webhooks
     are sent from Credyt. Required.
    :vartype secret: str
    """

    secret: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The signing secret for verifying webhook requests. Used to validate that webhooks are sent from
     Credyt. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        url: str,
        topics: list[str],
        connect: bool,
        enabled: bool,
        created_at: datetime.datetime,
        updated_at: datetime.datetime,
        secret: str,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class WebhookEventListItem(_Model):
    """Webhook event item for list responses.

    :ivar id: The unique identifier for the event. Required.
    :vartype id: str
    :ivar destination_id: The ID of the destination this event was sent to. Required.
    :vartype destination_id: str
    :ivar topic: The event topic/type. Required.
    :vartype topic: str
    :ivar time: The timestamp when the event occurred. Required.
    :vartype time: ~datetime.datetime
    :ivar successful_at: The timestamp when the event was successfully delivered, if applicable.
    :vartype successful_at: ~datetime.datetime
    :ivar failed_at: The timestamp when the event delivery failed, if applicable.
    :vartype failed_at: ~datetime.datetime
    :ivar metadata: Additional metadata about the event.
    :vartype metadata: dict[str, any]
    :ivar data: The event payload data. Required.
    :vartype data: any
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier for the event. Required."""
    destination_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The ID of the destination this event was sent to. Required."""
    topic: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The event topic/type. Required."""
    time: datetime.datetime = rest_field(visibility=["read", "create", "update", "delete", "query"], format="rfc3339")
    """The timestamp when the event occurred. Required."""
    successful_at: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The timestamp when the event was successfully delivered, if applicable."""
    failed_at: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The timestamp when the event delivery failed, if applicable."""
    metadata: Optional[dict[str, Any]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Additional metadata about the event."""
    data: Any = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The event payload data. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        destination_id: str,
        topic: str,
        time: datetime.datetime,
        data: Any,
        successful_at: Optional[datetime.datetime] = None,
        failed_at: Optional[datetime.datetime] = None,
        metadata: Optional[dict[str, Any]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
