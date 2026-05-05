# coding=utf-8
# pylint: disable=useless-super-delegation

from typing import Any, Mapping, Optional, TYPE_CHECKING, overload

from ....credytapi._utils.model_base import Model as _Model, rest_field

if TYPE_CHECKING:
    from .. import models as _models
    from ....credytapi import models as _credytapi_models4
    from ....credytapi.productcatalog import models as _credytapi_productcatalog_models5
    from ....credytapi.vendors import models as _credytapi_vendors_models5
    from ....credytapi.wallets import models as _credytapi_wallets_models5
    from ..webhooks import models as _webhooks_models2


class CursorPageWebhookEventListItem(_Model):
    """Cursor-based paged response of WebhookEventListItem.

    :ivar models: The current page of items. Required.
    :vartype models: list[~credyt.shared.webhooks.models.WebhookEventListItem]
    :ivar pagination: Pagination metadata. Required.
    :vartype pagination: ~credyt.shared.models.CursorPaginationMetadata
    """

    models: list["_webhooks_models2.WebhookEventListItem"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The current page of items. Required."""
    pagination: "_models.CursorPaginationMetadata" = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Pagination metadata. Required."""

    @overload
    def __init__(
        self,
        *,
        models: list["_webhooks_models2.WebhookEventListItem"],
        pagination: "_models.CursorPaginationMetadata",
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CursorPaginationMetadata(_Model):
    """Cursor-based pagination metadata.

    :ivar limit: The maximum number of items per page. Required.
    :vartype limit: int
    :ivar next: Cursor for the next page of results, if available.
    :vartype next: str
    :ivar prev: Cursor for the previous page of results, if available.
    :vartype prev: str
    """

    limit: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The maximum number of items per page. Required."""
    next: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Cursor for the next page of results, if available."""
    prev: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Cursor for the previous page of results, if available."""

    @overload
    def __init__(
        self,
        *,
        limit: int,
        next: Optional[str] = None,
        prev: Optional[str] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class ItemsWebhookDestinationWithoutSecret(_Model):
    """Items response of WebhookDestinationWithoutSecret.

    :ivar items_property: The current page of items. Required.
    :vartype items_property: list[~credyt.shared.webhooks.models.WebhookDestinationWithoutSecret]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    """

    items_property: list["_webhooks_models2.WebhookDestinationWithoutSecret"] = rest_field(
        name="items", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="items"
    )
    """The current page of items. Required."""
    total_count: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total count of items. Required."""

    @overload
    def __init__(
        self,
        *,
        items_property: list["_webhooks_models2.WebhookDestinationWithoutSecret"],
        total_count: int,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class PageConnectedAccount(_Model):
    """Paged response of ConnectedAccount.

    :ivar items_property: The current page of items. Required.
    :vartype items_property: list[~credytapi.models.ConnectedAccount]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    :ivar limit: The number of items to return. Required.
    :vartype limit: int
    :ivar offset: The number of items to offset. Required.
    :vartype offset: int
    """

    items_property: list["_credytapi_models4.ConnectedAccount"] = rest_field(
        name="items", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="items"
    )
    """The current page of items. Required."""
    total_count: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total count of items. Required."""
    limit: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to return. Required."""
    offset: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to offset. Required."""

    @overload
    def __init__(
        self,
        *,
        items_property: list["_credytapi_models4.ConnectedAccount"],
        total_count: int,
        limit: int,
        offset: int,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class PageCreditGrantItem(_Model):
    """Paged response of CreditGrantItem.

    :ivar items_property: The current page of items. Required.
    :vartype items_property: list[~credytapi.wallets.models.CreditGrantItem]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    :ivar limit: The number of items to return. Required.
    :vartype limit: int
    :ivar offset: The number of items to offset. Required.
    :vartype offset: int
    """

    items_property: list["_credytapi_wallets_models5.CreditGrantItem"] = rest_field(
        name="items", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="items"
    )
    """The current page of items. Required."""
    total_count: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total count of items. Required."""
    limit: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to return. Required."""
    offset: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to offset. Required."""

    @overload
    def __init__(
        self,
        *,
        items_property: list["_credytapi_wallets_models5.CreditGrantItem"],
        total_count: int,
        limit: int,
        offset: int,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class PageCustomerSummary(_Model):
    """Paged response of CustomerSummary.

    :ivar items_property: The current page of items. Required.
    :vartype items_property: list[~credytapi.models.CustomerSummary]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    :ivar limit: The number of items to return. Required.
    :vartype limit: int
    :ivar offset: The number of items to offset. Required.
    :vartype offset: int
    """

    items_property: list["_credytapi_models4.CustomerSummary"] = rest_field(
        name="items", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="items"
    )
    """The current page of items. Required."""
    total_count: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total count of items. Required."""
    limit: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to return. Required."""
    offset: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to offset. Required."""

    @overload
    def __init__(
        self,
        *,
        items_property: list["_credytapi_models4.CustomerSummary"],
        total_count: int,
        limit: int,
        offset: int,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class PageGetProductDataResponse(_Model):
    """Paged response of GetProductDataResponse.

    :ivar items_property: The current page of items. Required.
    :vartype items_property: list[~credytapi.productcatalog.models.GetProductDataResponse]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    :ivar limit: The number of items to return. Required.
    :vartype limit: int
    :ivar offset: The number of items to offset. Required.
    :vartype offset: int
    """

    items_property: list["_credytapi_productcatalog_models5.GetProductDataResponse"] = rest_field(
        name="items", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="items"
    )
    """The current page of items. Required."""
    total_count: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total count of items. Required."""
    limit: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to return. Required."""
    offset: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to offset. Required."""

    @overload
    def __init__(
        self,
        *,
        items_property: list["_credytapi_productcatalog_models5.GetProductDataResponse"],
        total_count: int,
        limit: int,
        offset: int,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class PageListAssetsItem(_Model):
    """Paged response of ListAssetsItem.

    :ivar items_property: The current page of items. Required.
    :vartype items_property: list[~credytapi.models.ListAssetsItem]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    :ivar limit: The number of items to return. Required.
    :vartype limit: int
    :ivar offset: The number of items to offset. Required.
    :vartype offset: int
    """

    items_property: list["_credytapi_models4.ListAssetsItem"] = rest_field(
        name="items", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="items"
    )
    """The current page of items. Required."""
    total_count: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total count of items. Required."""
    limit: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to return. Required."""
    offset: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to offset. Required."""

    @overload
    def __init__(
        self,
        *,
        items_property: list["_credytapi_models4.ListAssetsItem"],
        total_count: int,
        limit: int,
        offset: int,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class PageListEventsItem(_Model):
    """Paged response of ListEventsItem.

    :ivar items_property: The current page of items. Required.
    :vartype items_property: list[~credytapi.models.ListEventsItem]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    :ivar limit: The number of items to return. Required.
    :vartype limit: int
    :ivar offset: The number of items to offset. Required.
    :vartype offset: int
    """

    items_property: list["_credytapi_models4.ListEventsItem"] = rest_field(
        name="items", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="items"
    )
    """The current page of items. Required."""
    total_count: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total count of items. Required."""
    limit: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to return. Required."""
    offset: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to offset. Required."""

    @overload
    def __init__(
        self,
        *,
        items_property: list["_credytapi_models4.ListEventsItem"],
        total_count: int,
        limit: int,
        offset: int,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class PageProductSubscriberResponse(_Model):
    """Paged response of ProductSubscriberResponse.

    :ivar items_property: The current page of items. Required.
    :vartype items_property: list[~credytapi.productcatalog.models.ProductSubscriberResponse]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    :ivar limit: The number of items to return. Required.
    :vartype limit: int
    :ivar offset: The number of items to offset. Required.
    :vartype offset: int
    """

    items_property: list["_credytapi_productcatalog_models5.ProductSubscriberResponse"] = rest_field(
        name="items", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="items"
    )
    """The current page of items. Required."""
    total_count: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total count of items. Required."""
    limit: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to return. Required."""
    offset: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to offset. Required."""

    @overload
    def __init__(
        self,
        *,
        items_property: list["_credytapi_productcatalog_models5.ProductSubscriberResponse"],
        total_count: int,
        limit: int,
        offset: int,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class PageVendorSummary(_Model):
    """Paged response of VendorSummary.

    :ivar items_property: The current page of items. Required.
    :vartype items_property: list[~credytapi.vendors.models.VendorSummary]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    :ivar limit: The number of items to return. Required.
    :vartype limit: int
    :ivar offset: The number of items to offset. Required.
    :vartype offset: int
    """

    items_property: list["_credytapi_vendors_models5.VendorSummary"] = rest_field(
        name="items", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="items"
    )
    """The current page of items. Required."""
    total_count: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total count of items. Required."""
    limit: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to return. Required."""
    offset: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of items to offset. Required."""

    @overload
    def __init__(
        self,
        *,
        items_property: list["_credytapi_vendors_models5.VendorSummary"],
        total_count: int,
        limit: int,
        offset: int,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
