# pylint: disable=too-many-lines
# coding=utf-8
# pylint: disable=useless-super-delegation

import datetime
import decimal
from typing import Any, Literal, Mapping, Optional, TYPE_CHECKING, Union, overload

from ..._utils.model_base import Model as _Model, rest_field

if TYPE_CHECKING:
    from .. import models as _models
    from ... import _types, models as _models2


class CollectionMethodBase(_Model):
    """CollectionMethodBase.

    :ivar timing: When the collection should occur. Is either a Literal["in_advance"] type or a
     Literal["in_arrears"] type.
    :vartype timing: str or str
    """

    timing: Optional[Literal["in_advance", "in_arrears"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """When the collection should occur. Is either a Literal[\"in_advance\"] type or a
     Literal[\"in_arrears\"] type."""

    @overload
    def __init__(
        self,
        *,
        timing: Optional[Literal["in_advance", "in_arrears"]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class BalanceCollection(CollectionMethodBase):
    """BalanceCollection.

    :ivar timing: When the collection should occur. Is either a Literal["in_advance"] type or a
     Literal["in_arrears"] type.
    :vartype timing: str or str
    :ivar type: Required. Default value is "balance".
    :vartype type: str
    :ivar address: The address from which fees should be deducted. Defaults to the default account
     of the billing currency/asset.
    :vartype address: str
    """

    type: Literal["balance"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Required. Default value is \"balance\"."""
    address: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The address from which fees should be deducted. Defaults to the default account of the billing
     currency/asset."""

    @overload
    def __init__(
        self,
        *,
        timing: Optional[Literal["in_advance", "in_arrears"]] = None,
        address: Optional[str] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.type: Literal["balance"] = "balance"


class CalculatedFee(_Model):
    """CalculatedFee.

    :ivar price_id: The ID of the price to which this fee relates. Required.
    :vartype price_id: str
    :ivar price_name: The name of the price to which this fee relates. Required.
    :vartype price_name: str
    :ivar currency: The billing currency. Required.
    :vartype currency: str
    :ivar usage_id: The identifier of the priced usage event. Required.
    :vartype usage_id: str
    :ivar event_type: The usage event type that was matched. Required.
    :vartype event_type: str
    :ivar dimensions: The dimensions that were matched.
    :vartype dimensions: dict[str, str]
    :ivar usage_type: How usage was measured. Required. Known values are: "unit", "volume",
     "unit_and_volume", and "custom".
    :vartype usage_type: str or ~credytapi.productcatalog.models.UsageType
    :ivar volume_field: The event field used to determine the billable volume.
    :vartype volume_field: str
    :ivar input_volume: The volume used for calculation.
    :vartype input_volume: int
    :ivar unit_price: The unit price for unit-based usage pricing.
    :vartype unit_price: int
    :ivar volume_rate: The rate for volume-based usage pricing.
    :vartype volume_rate: int
    :ivar package_size: Number of volume units per package.
    :vartype package_size: int
    :ivar description: The fee description presented to the customer.
    :vartype description: str
    :ivar amount: The fee amount in the billing currency. Required.
    :vartype amount: int
    """

    price_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The ID of the price to which this fee relates. Required."""
    price_name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the price to which this fee relates. Required."""
    currency: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The billing currency. Required."""
    usage_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The identifier of the priced usage event. Required."""
    event_type: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The usage event type that was matched. Required."""
    dimensions: Optional[dict[str, str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The dimensions that were matched."""
    usage_type: Union[str, "_models.UsageType"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """How usage was measured. Required. Known values are: \"unit\", \"volume\", \"unit_and_volume\",
     and \"custom\"."""
    volume_field: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The event field used to determine the billable volume."""
    input_volume: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The volume used for calculation."""
    unit_price: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unit price for unit-based usage pricing."""
    volume_rate: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The rate for volume-based usage pricing."""
    package_size: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Number of volume units per package."""
    description: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The fee description presented to the customer."""
    amount: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The fee amount in the billing currency. Required."""

    @overload
    def __init__(
        self,
        *,
        price_id: str,
        price_name: str,
        currency: str,
        usage_id: str,
        event_type: str,
        usage_type: Union[str, "_models.UsageType"],
        amount: int,
        dimensions: Optional[dict[str, str]] = None,
        volume_field: Optional[str] = None,
        input_volume: Optional[int] = None,
        unit_price: Optional[int] = None,
        volume_rate: Optional[int] = None,
        package_size: Optional[int] = None,
        description: Optional[str] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateProductRequest(_Model):
    """CreateProductRequest.

    :ivar name: The customer facing name of the product. Required.
    :vartype name: str
    :ivar code: A unique code for the product. This can be used when subscribing customers to
     products. Required.
    :vartype code: str
    :ivar prices: The product's pricing. Required.
    :vartype prices: list[~credytapi.productcatalog.models.UsageBasedPrice or
     ~credytapi.productcatalog.models.FixedPrice]
    :ivar entitlements: Right-to-use grants added as part of a bundle or promotion.
    :vartype entitlements: list[~credytapi.productcatalog.models.Entitlement]
    :ivar publish: Whether to immediately publish the product. Published products can only be
     modified by creating a new version.
    :vartype publish: bool
    """

    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The customer facing name of the product. Required."""
    code: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A unique code for the product. This can be used when subscribing customers to products.
     Required."""
    prices: list["_types.PriceVariant"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The product's pricing. Required."""
    entitlements: Optional[list["_models.Entitlement"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Right-to-use grants added as part of a bundle or promotion."""
    publish: Optional[bool] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Whether to immediately publish the product. Published products can only be modified by creating
     a new version."""

    @overload
    def __init__(
        self,
        *,
        name: str,
        code: str,
        prices: list["_types.PriceVariant"],
        entitlements: Optional[list["_models.Entitlement"]] = None,
        publish: Optional[bool] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateProductResponse(_Model):
    """The result of a product creation request.

    :ivar id: The unique identifier of the product. Required.
    :vartype id: str
    :ivar code: A unique code for the product. This can be used when subscribing customers to
     products. Required.
    :vartype code: str
    :ivar version: The version of the product. Required.
    :vartype version: int
    :ivar status: The status of the product. Required. Known values are: "draft", "published", and
     "archived".
    :vartype status: str or ~credytapi.productcatalog.models.ProductVersionStatus
    :ivar is_default: Whether this is the default version of the product. Required.
    :vartype is_default: bool
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier of the product. Required."""
    code: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A unique code for the product. This can be used when subscribing customers to products.
     Required."""
    version: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The version of the product. Required."""
    status: Union[str, "_models.ProductVersionStatus"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The status of the product. Required. Known values are: \"draft\", \"published\", and
     \"archived\"."""
    is_default: bool = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Whether this is the default version of the product. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        code: str,
        version: int,
        status: Union[str, "_models.ProductVersionStatus"],
        is_default: bool,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateProductVersionRequest(_Model):
    """A request to create a new version of an existing product.

    :ivar entitlements: Right-to-use grants added as part of a bundle or promotion.
    :vartype entitlements: list[~credytapi.productcatalog.models.Entitlement]
    :ivar prices: The product's pricing. Required.
    :vartype prices: list[~credytapi.productcatalog.models.UsageBasedPrice or
     ~credytapi.productcatalog.models.FixedPrice]
    :ivar publish: Whether to immediately publish the product version.
    :vartype publish: bool
    """

    entitlements: Optional[list["_models.Entitlement"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Right-to-use grants added as part of a bundle or promotion."""
    prices: list["_types.PriceVariant"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The product's pricing. Required."""
    publish: Optional[bool] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Whether to immediately publish the product version."""

    @overload
    def __init__(
        self,
        *,
        prices: list["_types.PriceVariant"],
        entitlements: Optional[list["_models.Entitlement"]] = None,
        publish: Optional[bool] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateProductVersionResponse(_Model):
    """The result of creating a new version of an existing product.

    :ivar id: The unique identifier of the product. Required.
    :vartype id: str
    :ivar code: A unique code for the product. This can be used when subscribing customers to
     products. Required.
    :vartype code: str
    :ivar version: The version of the product. Required.
    :vartype version: int
    :ivar status: The status of the product. Required. Known values are: "draft", "published", and
     "archived".
    :vartype status: str or ~credytapi.productcatalog.models.ProductVersionStatus
    :ivar is_default: Whether this is the default version of the product. Required.
    :vartype is_default: bool
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier of the product. Required."""
    code: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A unique code for the product. This can be used when subscribing customers to products.
     Required."""
    version: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The version of the product. Required."""
    status: Union[str, "_models.ProductVersionStatus"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The status of the product. Required. Known values are: \"draft\", \"published\", and
     \"archived\"."""
    is_default: bool = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Whether this is the default version of the product. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        code: str,
        version: int,
        status: Union[str, "_models.ProductVersionStatus"],
        is_default: bool,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class DimensionalPrice(_Model):
    """DimensionalPrice.

    :ivar name: An optional name that describes the dimensions this price applies to.
    :vartype name: str
    :ivar dimensions: Dimensions for which this price applies e.g. { payment_method: 'Visa' }.
     Required.
    :vartype dimensions: dict[str, str]
    :ivar values_property: The price values for this dimension. Required.
    :vartype values_property: list[~credytapi.productcatalog.models.PriceValue]
    """

    name: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """An optional name that describes the dimensions this price applies to."""
    dimensions: dict[str, str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Dimensions for which this price applies e.g. { payment_method: 'Visa' }. Required."""
    values_property: list["_models.PriceValue"] = rest_field(
        name="values", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="values"
    )
    """The price values for this dimension. Required."""

    @overload
    def __init__(
        self,
        *,
        dimensions: dict[str, str],
        values_property: list["_models.PriceValue"],
        name: Optional[str] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class Entitlement(_Model):
    """Entitlement.

    :ivar name: The customer facing name of the entitlement. Required.
    :vartype name: str
    :ivar asset: The custom asset used for the entitlement. Required.
    :vartype asset: str
    :ivar amount: The amount of credits received in the entitlement. Required.
    :vartype amount: ~decimal.Decimal
    :ivar purpose: The purpose of the entitlement. Required. Known values are: "bundled" and
     "promotion".
    :vartype purpose: str or ~credytapi.productcatalog.models.EntitlementPurpose
    :ivar lifecycle: The lifecycle of the entitlements. Required.
    :vartype lifecycle: ~credytapi.productcatalog.models.EntitlementLifecycle
    :ivar accounting: How revenue is recorded for this entitlement.
    :vartype accounting: ~credytapi.productcatalog.models.EntitlementAccounting
    :ivar priority: Dictates the consumption order. Lower scores are used first.
    :vartype priority: int
    """

    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The customer facing name of the entitlement. Required."""
    asset: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The custom asset used for the entitlement. Required."""
    amount: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The amount of credits received in the entitlement. Required."""
    purpose: Union[str, "_models.EntitlementPurpose"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The purpose of the entitlement. Required. Known values are: \"bundled\" and \"promotion\"."""
    lifecycle: "_models.EntitlementLifecycle" = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The lifecycle of the entitlements. Required."""
    accounting: Optional["_models.EntitlementAccounting"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """How revenue is recorded for this entitlement."""
    priority: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Dictates the consumption order. Lower scores are used first."""

    @overload
    def __init__(
        self,
        *,
        name: str,
        asset: str,
        amount: decimal.Decimal,
        purpose: Union[str, "_models.EntitlementPurpose"],
        lifecycle: "_models.EntitlementLifecycle",
        accounting: Optional["_models.EntitlementAccounting"] = None,
        priority: Optional[int] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class EntitlementAccounting(_Model):
    """EntitlementAccounting.

    :ivar revenue_basis: The amount of revenue "earned" per unit used. Required.
    :vartype revenue_basis: ~decimal.Decimal
    :ivar cost_basis: The internal cost (COGS) to expense per unit used. Required. "auto"
    :vartype cost_basis: str or ~credytapi.productcatalog.models.CostBasis
    """

    revenue_basis: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The amount of revenue \"earned\" per unit used. Required."""
    cost_basis: Union[str, "_models.CostBasis"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The internal cost (COGS) to expense per unit used. Required. \"auto\""""

    @overload
    def __init__(
        self,
        *,
        revenue_basis: decimal.Decimal,
        cost_basis: Union[str, "_models.CostBasis"],
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class EntitlementLifecycle(_Model):
    """EntitlementLifecycle.

    :ivar duration: The period the entitlement lasts for or is refreshed. Required. Known values
     are: "day", "week", "month", and "year".
    :vartype duration: str or ~credytapi.productcatalog.models.Interval
    :ivar duration_count: The number of duration units. A value of 2 with a month duration means 2
     months. Defaults to 1.
    :vartype duration_count: int
    :ivar refresh: Whether to refresh the entitlement when the duration ends. Leave null for
     one-off entitlement.
    :vartype refresh: ~credytapi.productcatalog.models.EntitlementRefresh
    """

    duration: Union[str, "_models.Interval"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The period the entitlement lasts for or is refreshed. Required. Known values are: \"day\",
     \"week\", \"month\", and \"year\"."""
    duration_count: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of duration units. A value of 2 with a month duration means 2 months. Defaults to 1."""
    refresh: Optional["_models.EntitlementRefresh"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Whether to refresh the entitlement when the duration ends. Leave null for one-off entitlement."""

    @overload
    def __init__(
        self,
        *,
        duration: Union[str, "_models.Interval"],
        duration_count: Optional[int] = None,
        refresh: Optional["_models.EntitlementRefresh"] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class EntitlementRefresh(_Model):
    """EntitlementRefresh.

    :ivar strategy: The strategy to use for entitlement refresh. Required. Known values are:
     "expire_and_replace" and "rollover".
    :vartype strategy: str or ~credytapi.productcatalog.models.EntitlementRefreshStrategy
    """

    strategy: Union[str, "_models.EntitlementRefreshStrategy"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The strategy to use for entitlement refresh. Required. Known values are: \"expire_and_replace\"
     and \"rollover\"."""

    @overload
    def __init__(
        self,
        *,
        strategy: Union[str, "_models.EntitlementRefreshStrategy"],
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class FixedAssetPricing(_Model):
    """Defines the pricing for billing in a specific asset or currency.

    :ivar asset: The currency of the pricing. Required. Is one of the following types: str
    :vartype asset: str or str
    :ivar values_property: The asset denominated prices. Required.
    :vartype values_property: list[~credytapi.productcatalog.models.FixedPriceValue]
    """

    asset: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The currency of the pricing. Required. Is one of the following types: str"""
    values_property: list["_models.FixedPriceValue"] = rest_field(
        name="values", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="values"
    )
    """The asset denominated prices. Required."""

    @overload
    def __init__(
        self,
        *,
        asset: str,
        values_property: list["_models.FixedPriceValue"],
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class PriceBase(_Model):
    """Defines the billing structure, usage, pricing and collection details.

    :ivar id: The unique identifier for the price.
    :vartype id: str
    :ivar name: Human-readable name for the price. Required.
    :vartype name: str
    :ivar pricing_model: Flat for single price, tiered for multiple tiers, bulk for volume-based
     pricing, package for bundled services. Known values are: "flat", "tiered", "bulk", and
     "package".
    :vartype pricing_model: str or ~credytapi.productcatalog.models.PricingModel
    :ivar tiering: Tiering rules if pricing model is tiered or bulk.
    :vartype tiering: ~credytapi.productcatalog.models.Tiering
    :ivar collection: How and when the charge is collected. Is either a BalanceCollection type or a
     InvoiceCollection type.
    :vartype collection: ~credytapi.productcatalog.models.BalanceCollection or
     ~credytapi.productcatalog.models.InvoiceCollection
    :ivar funding_destination: Where the funds are collected, e.g. a wallet or custom credit
     account.
    :vartype funding_destination: ~credytapi.productcatalog.models.FundingDestination
    """

    id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier for the price."""
    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Human-readable name for the price. Required."""
    pricing_model: Optional[Union[str, "_models.PricingModel"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Flat for single price, tiered for multiple tiers, bulk for volume-based pricing, package for
     bundled services. Known values are: \"flat\", \"tiered\", \"bulk\", and \"package\"."""
    tiering: Optional["_models.Tiering"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Tiering rules if pricing model is tiered or bulk."""
    collection: Optional["_types.CollectionMethodVariant"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """How and when the charge is collected. Is either a BalanceCollection type or a InvoiceCollection
     type."""
    funding_destination: Optional["_models.FundingDestination"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Where the funds are collected, e.g. a wallet or custom credit account."""

    @overload
    def __init__(
        self,
        *,
        name: str,
        id: Optional[str] = None,  # pylint: disable=redefined-builtin
        pricing_model: Optional[Union[str, "_models.PricingModel"]] = None,
        tiering: Optional["_models.Tiering"] = None,
        collection: Optional["_types.CollectionMethodVariant"] = None,
        funding_destination: Optional["_models.FundingDestination"] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class FixedPrice(PriceBase):
    """FixedPrice.

    :ivar id: The unique identifier for the price.
    :vartype id: str
    :ivar name: Human-readable name for the price. Required.
    :vartype name: str
    :ivar pricing_model: Flat for single price, tiered for multiple tiers, bulk for volume-based
     pricing, package for bundled services. Known values are: "flat", "tiered", "bulk", and
     "package".
    :vartype pricing_model: str or ~credytapi.productcatalog.models.PricingModel
    :ivar tiering: Tiering rules if pricing model is tiered or bulk.
    :vartype tiering: ~credytapi.productcatalog.models.Tiering
    :ivar collection: How and when the charge is collected. Is either a BalanceCollection type or a
     InvoiceCollection type.
    :vartype collection: ~credytapi.productcatalog.models.BalanceCollection or
     ~credytapi.productcatalog.models.InvoiceCollection
    :ivar funding_destination: Where the funds are collected, e.g. a wallet or custom credit
     account.
    :vartype funding_destination: ~credytapi.productcatalog.models.FundingDestination
    :ivar type: Required. Default value is "fixed".
    :vartype type: str
    :ivar billing_model: Defines the billing cadence or nature of the charge. Required. Is either a
     OneTimeBilling type or a RecurringBilling type.
    :vartype billing_model: ~credytapi.productcatalog.models.OneTimeBilling or
     ~credytapi.productcatalog.models.RecurringBilling
    :ivar pricing: Fixed price in a fiat currency. Required.
    :vartype pricing: list[~credytapi.productcatalog.models.FixedAssetPricing]
    """

    type: Literal["fixed"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Required. Default value is \"fixed\"."""
    billing_model: "_types.FixedBillingModelVariant" = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Defines the billing cadence or nature of the charge. Required. Is either a OneTimeBilling type
     or a RecurringBilling type."""
    pricing: list["_models.FixedAssetPricing"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Fixed price in a fiat currency. Required."""

    @overload
    def __init__(
        self,
        *,
        name: str,
        billing_model: "_types.FixedBillingModelVariant",
        pricing: list["_models.FixedAssetPricing"],
        id: Optional[str] = None,  # pylint: disable=redefined-builtin
        pricing_model: Optional[Union[str, "_models.PricingModel"]] = None,
        tiering: Optional["_models.Tiering"] = None,
        collection: Optional["_types.CollectionMethodVariant"] = None,
        funding_destination: Optional["_models.FundingDestination"] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.type: Literal["fixed"] = "fixed"


class FixedPriceValue(_Model):
    """Defines the value of a fixed price.

    :ivar name: An optional name for the price value e.g. 'Monthly Subscription'.
    :vartype name: str
    :ivar unit_price: The fixed price per unit. Required.
    :vartype unit_price: int
    :ivar quantity: The number of units purchased.
    :vartype quantity: int
    """

    name: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """An optional name for the price value e.g. 'Monthly Subscription'."""
    unit_price: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The fixed price per unit. Required."""
    quantity: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of units purchased."""

    @overload
    def __init__(
        self,
        *,
        unit_price: int,
        name: Optional[str] = None,
        quantity: Optional[int] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class FundingDestination(_Model):
    """FundingDestination.

    :ivar address: The account where the funds are collected from. Required.
    :vartype address: str
    :ivar currency: Currency of the funding destination, if it differs from the collection
     currency.
    :vartype currency: str
    :ivar exchange_rate: Optional exchange rate override.
    :vartype exchange_rate: ~decimal.Decimal
    """

    address: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The account where the funds are collected from. Required."""
    currency: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Currency of the funding destination, if it differs from the collection currency."""
    exchange_rate: Optional[decimal.Decimal] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Optional exchange rate override."""

    @overload
    def __init__(
        self,
        *,
        address: str,
        currency: Optional[str] = None,
        exchange_rate: Optional[decimal.Decimal] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class GetProductDataResponse(_Model):
    """GetProductDataResponse.

    :ivar id: The unique identifier of the product. Required.
    :vartype id: str
    :ivar code: A unique code for the product. This can be used when subscribing customers to
     products. Required.
    :vartype code: str
    :ivar name: The customer facing name of the product. Required.
    :vartype name: str
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier of the product. Required."""
    code: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A unique code for the product. This can be used when subscribing customers to products.
     Required."""
    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The customer facing name of the product. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        code: str,
        name: str,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class GetProductResponse(_Model):
    """Returns the details of an existing product.

    :ivar id: The unique identifier of the product. Required.
    :vartype id: str
    :ivar code: A unique code for the product. This can be used when subscribing customers to
     products. Required.
    :vartype code: str
    :ivar name: The customer facing name of the product. Required.
    :vartype name: str
    :ivar default_version: Required.
    :vartype default_version: ~credytapi.productcatalog.models.GetProductResponseDefaultVersion
    :ivar versions: The product's versions, sorted by newest first. Required.
    :vartype versions: list[~credytapi.productcatalog.models.ProductVersionReference]
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier of the product. Required."""
    code: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A unique code for the product. This can be used when subscribing customers to products.
     Required."""
    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The customer facing name of the product. Required."""
    default_version: "_models.GetProductResponseDefaultVersion" = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Required."""
    versions: list["_models.ProductVersionReference"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The product's versions, sorted by newest first. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        code: str,
        name: str,
        default_version: "_models.GetProductResponseDefaultVersion",
        versions: list["_models.ProductVersionReference"],
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class GetProductResponseDefaultVersion(_Model):
    """GetProductResponseDefaultVersion.

    :ivar version: The version number of the product. Required.
    :vartype version: int
    :ivar entitlements: Right-to-use grants added as part of a bundle or promotion. Required.
    :vartype entitlements: list[~credytapi.productcatalog.models.Entitlement]
    :ivar prices: The default version's pricing. Required.
    :vartype prices: list[~credytapi.productcatalog.models.UsageBasedPrice or
     ~credytapi.productcatalog.models.FixedPrice]
    """

    version: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The version number of the product. Required."""
    entitlements: list["_models.Entitlement"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Right-to-use grants added as part of a bundle or promotion. Required."""
    prices: list["_types.PriceVariant"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The default version's pricing. Required."""

    @overload
    def __init__(
        self,
        *,
        version: int,
        entitlements: list["_models.Entitlement"],
        prices: list["_types.PriceVariant"],
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class GetProductVersionResponse(_Model):
    """GetProductVersionResponse.

    :ivar id: The unique identifier of the product. Required.
    :vartype id: str
    :ivar version: The version of the product. Required.
    :vartype version: int
    :ivar code: A unique code for the product. This can be used when subscribing customers to
     products. Required.
    :vartype code: str
    :ivar name: The customer facing name of the product. Required.
    :vartype name: str
    :ivar prices: The product's pricing. Required.
    :vartype prices: list[~credytapi.productcatalog.models.UsageBasedPrice or
     ~credytapi.productcatalog.models.FixedPrice]
    :ivar entitlements: Right-to-use grants added as part of a bundle or promotion. Required.
    :vartype entitlements: list[~credytapi.productcatalog.models.Entitlement]
    :ivar status: The status of the product. Required. Known values are: "draft", "published", and
     "archived".
    :vartype status: str or ~credytapi.productcatalog.models.ProductVersionStatus
    :ivar is_default: Whether this is the default version of the product. Required.
    :vartype is_default: bool
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier of the product. Required."""
    version: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The version of the product. Required."""
    code: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A unique code for the product. This can be used when subscribing customers to products.
     Required."""
    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The customer facing name of the product. Required."""
    prices: list["_types.PriceVariant"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The product's pricing. Required."""
    entitlements: list["_models.Entitlement"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Right-to-use grants added as part of a bundle or promotion. Required."""
    status: Union[str, "_models.ProductVersionStatus"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The status of the product. Required. Known values are: \"draft\", \"published\", and
     \"archived\"."""
    is_default: bool = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Whether this is the default version of the product. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        version: int,
        code: str,
        name: str,
        prices: list["_types.PriceVariant"],
        entitlements: list["_models.Entitlement"],
        status: Union[str, "_models.ProductVersionStatus"],
        is_default: bool,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class InvoiceCollection(CollectionMethodBase):
    """InvoiceCollection.

    :ivar timing: When the collection should occur. Is either a Literal["in_advance"] type or a
     Literal["in_arrears"] type.
    :vartype timing: str or str
    :ivar type: Required. Default value is "invoice".
    :vartype type: str
    """

    type: Literal["invoice"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Required. Default value is \"invoice\"."""

    @overload
    def __init__(
        self,
        *,
        timing: Optional[Literal["in_advance", "in_arrears"]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.type: Literal["invoice"] = "invoice"


class OneTimeBilling(_Model):
    """Represents a price that is billed once during the subscription period.

    :ivar type: Required. Default value is "one_time".
    :vartype type: str
    :ivar one_time: The one-time billing configuration. Required.
    :vartype one_time: ~credytapi.productcatalog.models.OneTimeBillingOneTime
    """

    type: Literal["one_time"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Required. Default value is \"one_time\"."""
    one_time: "_models.OneTimeBillingOneTime" = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The one-time billing configuration. Required."""

    @overload
    def __init__(
        self,
        *,
        one_time: "_models.OneTimeBillingOneTime",
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.type: Literal["one_time"] = "one_time"


class OneTimeBillingOneTime(_Model):
    """OneTimeBillingOneTime.

    :ivar service_period: ISO 8601-style duration e.g. 'P3M' or 'P90D' for 3 months or 90 days.
    :vartype service_period: str
    """

    service_period: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """ISO 8601-style duration e.g. 'P3M' or 'P90D' for 3 months or 90 days."""

    @overload
    def __init__(
        self,
        *,
        service_period: Optional[str] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class PriceValue(_Model):
    """Defines the value of a price.

    :ivar name: An optional name for the price value e.g. 'Visa Cards'.
    :vartype name: str
    :ivar up_to: Upper bound if using tiered pricing.
    :vartype up_to: int
    :ivar unit_price: The unit price for unit-based usage pricing.
    :vartype unit_price: int
    :ivar volume_rate: The rate for volume-based usage pricing.
    :vartype volume_rate: int
    :ivar package_size: Number of volume units per package.
    :vartype package_size: int
    :ivar max_amount: Maximum amount charged per event.
    :vartype max_amount: int
    :ivar min_amount: Minimum amount charged per event.
    :vartype min_amount: int
    """

    name: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """An optional name for the price value e.g. 'Visa Cards'."""
    up_to: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Upper bound if using tiered pricing."""
    unit_price: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unit price for unit-based usage pricing."""
    volume_rate: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The rate for volume-based usage pricing."""
    package_size: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Number of volume units per package."""
    max_amount: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Maximum amount charged per event."""
    min_amount: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Minimum amount charged per event."""

    @overload
    def __init__(
        self,
        *,
        name: Optional[str] = None,
        up_to: Optional[int] = None,
        unit_price: Optional[int] = None,
        volume_rate: Optional[int] = None,
        package_size: Optional[int] = None,
        max_amount: Optional[int] = None,
        min_amount: Optional[int] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class ProductSubscriberResponse(_Model):
    """ProductSubscriberResponse.

    :ivar customer_id: The unique identifier of the customer. Required.
    :vartype customer_id: str
    :ivar customer_name: The name of the customer. Required.
    :vartype customer_name: str
    :ivar external_id: Your external identifier for the customer.
    :vartype external_id: str
    :ivar email: The customer's email address.
    :vartype email: str
    :ivar subscription_id: The unique identifier of the subscription. Required.
    :vartype subscription_id: str
    :ivar subscription_status: The status of the subscription. Required.
    :vartype subscription_status: str
    :ivar started_at: When the subscription started. Required.
    :vartype started_at: ~datetime.datetime
    :ivar renews_at: When the subscription next renews.
    :vartype renews_at: ~datetime.datetime
    :ivar product_rate_plan_id: The ID of the product rate plan the customer is subscribed to.
     Required.
    :vartype product_rate_plan_id: str
    :ivar version: The version of the product rate plan. Required.
    :vartype version: int
    """

    customer_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier of the customer. Required."""
    customer_name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the customer. Required."""
    external_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your external identifier for the customer."""
    email: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The customer's email address."""
    subscription_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier of the subscription. Required."""
    subscription_status: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The status of the subscription. Required."""
    started_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """When the subscription started. Required."""
    renews_at: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """When the subscription next renews."""
    product_rate_plan_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The ID of the product rate plan the customer is subscribed to. Required."""
    version: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The version of the product rate plan. Required."""

    @overload
    def __init__(
        self,
        *,
        customer_id: str,
        customer_name: str,
        subscription_id: str,
        subscription_status: str,
        started_at: datetime.datetime,
        product_rate_plan_id: str,
        version: int,
        external_id: Optional[str] = None,
        email: Optional[str] = None,
        renews_at: Optional[datetime.datetime] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class ProductVersionReference(_Model):
    """ProductVersionReference.

    :ivar version: The version of the product. Required.
    :vartype version: int
    :ivar created_at: The date and time the version was created. Required.
    :vartype created_at: ~datetime.datetime
    :ivar status: The status of the version. Required. Known values are: "draft", "published", and
     "archived".
    :vartype status: str or ~credytapi.productcatalog.models.ProductVersionStatus
    """

    version: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The version of the product. Required."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date and time the version was created. Required."""
    status: Union[str, "_models.ProductVersionStatus"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The status of the version. Required. Known values are: \"draft\", \"published\", and
     \"archived\"."""

    @overload
    def __init__(
        self,
        *,
        version: int,
        created_at: datetime.datetime,
        status: Union[str, "_models.ProductVersionStatus"],
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class RealTimeBilling(_Model):
    """Represents a price that applies to usage.

    :ivar type: Required. Default value is "real_time".
    :vartype type: str
    """

    type: Literal["real_time"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Required. Default value is \"real_time\"."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.type: Literal["real_time"] = "real_time"


class RecurringBilling(_Model):
    """Represents a price that is billed on a recurring schedule.

    :ivar type: Required. Default value is "recurring".
    :vartype type: str
    :ivar recurring: The recurring billing configuration. Required.
    :vartype recurring: ~credytapi.productcatalog.models.RecurringBillingRecurring
    """

    type: Literal["recurring"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Required. Default value is \"recurring\"."""
    recurring: "_models.RecurringBillingRecurring" = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The recurring billing configuration. Required."""

    @overload
    def __init__(
        self,
        *,
        recurring: "_models.RecurringBillingRecurring",
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.type: Literal["recurring"] = "recurring"


class RecurringBillingRecurring(_Model):
    """RecurringBillingRecurring.

    :ivar interval: The unit of time for the billing cycle. Required. Known values are: "day",
     "week", "month", and "year".
    :vartype interval: str or ~credytapi.productcatalog.models.Interval
    :ivar interval_count: The number of intervals between billings. For example, ``interval:
     month`` and ``interval_count: 3`` bills every 3 months.
    :vartype interval_count: int
    """

    interval: Union[str, "_models.Interval"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unit of time for the billing cycle. Required. Known values are: \"day\", \"week\",
     \"month\", and \"year\"."""
    interval_count: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of intervals between billings. For example, ``interval: month`` and
     ``interval_count: 3`` bills every 3 months."""

    @overload
    def __init__(
        self,
        *,
        interval: Union[str, "_models.Interval"],
        interval_count: Optional[int] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class SimulateUsageRequest(_Model):
    """SimulateUsageRequest.

    :ivar events: The usage events. Required.
    :vartype events: list[~credytapi.models.UsageEvent]
    """

    events: list["_models2.UsageEvent"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The usage events. Required."""

    @overload
    def __init__(
        self,
        *,
        events: list["_models2.UsageEvent"],
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class SimulateUsageResponse(_Model):
    """SimulateUsageResponse.

    :ivar fees: The fees that were calculated for the provided usage events. Required.
    :vartype fees: list[~credytapi.productcatalog.models.CalculatedFee]
    :ivar warnings: Warnings if no fees are returned for a given usage event.
    :vartype warnings: list[str]
    """

    fees: list["_models.CalculatedFee"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The fees that were calculated for the provided usage events. Required."""
    warnings: Optional[list[str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Warnings if no fees are returned for a given usage event."""

    @overload
    def __init__(
        self,
        *,
        fees: list["_models.CalculatedFee"],
        warnings: Optional[list[str]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class Tiering(_Model):
    """Defines the tiering structure for tiered or bulk pricing models.

    :ivar basis: Basis for tiering—required for tiered and bulk models. Known values are: "unit",
     "volume", "package", and "custom".
    :vartype basis: str or ~credytapi.productcatalog.models.TierBasis
    :ivar period: Cadence for resetting tiers. Defaults to billing cadence for recurring payments.
     Known values are: "lifetime", "monthly", "quarterly", "yearly", and "custom".
    :vartype period: str or ~credytapi.productcatalog.models.TierCadence
    """

    basis: Optional[Union[str, "_models.TierBasis"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Basis for tiering—required for tiered and bulk models. Known values are: \"unit\", \"volume\",
     \"package\", and \"custom\"."""
    period: Optional[Union[str, "_models.TierCadence"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Cadence for resetting tiers. Defaults to billing cadence for recurring payments. Known values
     are: \"lifetime\", \"monthly\", \"quarterly\", \"yearly\", and \"custom\"."""

    @overload
    def __init__(
        self,
        *,
        basis: Optional[Union[str, "_models.TierBasis"]] = None,
        period: Optional[Union[str, "_models.TierCadence"]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class UpdateProductVersionRequest(_Model):
    """UpdateProductVersionRequest.

    :ivar publish: Whether to publish the product version.
    :vartype publish: bool
    :ivar make_default: Whether to make this the default version of the product. Only published
     versions can be made default.
    :vartype make_default: bool
    """

    publish: Optional[bool] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Whether to publish the product version."""
    make_default: Optional[bool] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Whether to make this the default version of the product. Only published versions can be made
     default."""

    @overload
    def __init__(
        self,
        *,
        publish: Optional[bool] = None,
        make_default: Optional[bool] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class UsageBasedAssetPricing(_Model):
    """Defines the pricing for billing in a specific asset or currency.

    :ivar asset: The currency or asset of the pricing. Required. Is one of the following types: str
    :vartype asset: str or str
    :ivar values_property: The asset denominated prices. Required. Is either a [PriceValue] type or
     a [DimensionalPrice] type.
    :vartype values_property: list[~credytapi.productcatalog.models.PriceValue] or
     list[~credytapi.productcatalog.models.DimensionalPrice]
    """

    asset: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The currency or asset of the pricing. Required. Is one of the following types: str"""
    values_property: Union[list["_models.PriceValue"], list["_models.DimensionalPrice"]] = rest_field(
        name="values", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="values"
    )
    """The asset denominated prices. Required. Is either a [PriceValue] type or a [DimensionalPrice]
     type."""

    @overload
    def __init__(
        self,
        *,
        asset: str,
        values_property: Union[list["_models.PriceValue"], list["_models.DimensionalPrice"]],
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class UsageBasedPrice(PriceBase):
    """UsageBasedPrice.

    :ivar id: The unique identifier for the price.
    :vartype id: str
    :ivar name: Human-readable name for the price. Required.
    :vartype name: str
    :ivar pricing_model: Flat for single price, tiered for multiple tiers, bulk for volume-based
     pricing, package for bundled services. Known values are: "flat", "tiered", "bulk", and
     "package".
    :vartype pricing_model: str or ~credytapi.productcatalog.models.PricingModel
    :ivar tiering: Tiering rules if pricing model is tiered or bulk.
    :vartype tiering: ~credytapi.productcatalog.models.Tiering
    :ivar collection: How and when the charge is collected. Is either a BalanceCollection type or a
     InvoiceCollection type.
    :vartype collection: ~credytapi.productcatalog.models.BalanceCollection or
     ~credytapi.productcatalog.models.InvoiceCollection
    :ivar funding_destination: Where the funds are collected, e.g. a wallet or custom credit
     account.
    :vartype funding_destination: ~credytapi.productcatalog.models.FundingDestination
    :ivar type: Required. Default value is "usage_based".
    :vartype type: str
    :ivar usage_calculation: Usage calculation rules for usage-based pricing only. Required.
    :vartype usage_calculation: ~credytapi.productcatalog.models.UsageCalculation
    :ivar billing_model: Defines the billing cadence or nature of the charge. Required. Is one of
     the following types: OneTimeBilling, RecurringBilling, RealTimeBilling
    :vartype billing_model: ~credytapi.productcatalog.models.OneTimeBilling or
     ~credytapi.productcatalog.models.RecurringBilling or
     ~credytapi.productcatalog.models.RealTimeBilling
    :ivar pricing: Usage-based pricing in either fiat currencies or custom assets. Required.
    :vartype pricing: list[~credytapi.productcatalog.models.UsageBasedAssetPricing]
    """

    type: Literal["usage_based"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Required. Default value is \"usage_based\"."""
    usage_calculation: "_models.UsageCalculation" = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Usage calculation rules for usage-based pricing only. Required."""
    billing_model: "_types.UsageBasedBillingModelVariant" = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Defines the billing cadence or nature of the charge. Required. Is one of the following types:
     OneTimeBilling, RecurringBilling, RealTimeBilling"""
    pricing: list["_models.UsageBasedAssetPricing"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Usage-based pricing in either fiat currencies or custom assets. Required."""

    @overload
    def __init__(
        self,
        *,
        name: str,
        usage_calculation: "_models.UsageCalculation",
        billing_model: "_types.UsageBasedBillingModelVariant",
        pricing: list["_models.UsageBasedAssetPricing"],
        id: Optional[str] = None,  # pylint: disable=redefined-builtin
        pricing_model: Optional[Union[str, "_models.PricingModel"]] = None,
        tiering: Optional["_models.Tiering"] = None,
        collection: Optional["_types.CollectionMethodVariant"] = None,
        funding_destination: Optional["_models.FundingDestination"] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.type: Literal["usage_based"] = "usage_based"


class UsageCalculation(_Model):
    """Defines how usage is calculated for usage-based pricing.

    :ivar event_type: The type of event to monitor for usage. Required.
    :vartype event_type: str
    :ivar usage_type: How usage is measured. Required. Known values are: "unit", "volume",
     "unit_and_volume", and "custom".
    :vartype usage_type: str or ~credytapi.productcatalog.models.UsageType
    :ivar unit_aggregation: The method or custom expression used to aggregate units. Is either a
     Literal["count"] type or a str type.
    :vartype unit_aggregation: str or str
    :ivar volume_field: The field that contains the volume amount.
    :vartype volume_field: str
    :ivar volume_aggregation: The expression used to aggregate the volume field. Is either a
     Literal["sum"] type or a str type.
    :vartype volume_aggregation: str or str
    :ivar billable_dimensions: Dimensions to split usage pricing by e.g. ['payment_method'].
    :vartype billable_dimensions: list[str]
    :ivar source_reference_field: The field referencing the source object the fee applies to.
    :vartype source_reference_field: str
    """

    event_type: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The type of event to monitor for usage. Required."""
    usage_type: Union[str, "_models.UsageType"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """How usage is measured. Required. Known values are: \"unit\", \"volume\", \"unit_and_volume\",
     and \"custom\"."""
    unit_aggregation: Optional[Union[Literal["count"], str]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The method or custom expression used to aggregate units. Is either a Literal[\"count\"] type or
     a str type."""
    volume_field: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The field that contains the volume amount."""
    volume_aggregation: Optional[Union[Literal["sum"], str]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The expression used to aggregate the volume field. Is either a Literal[\"sum\"] type or a str
     type."""
    billable_dimensions: Optional[list[str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Dimensions to split usage pricing by e.g. ['payment_method']."""
    source_reference_field: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The field referencing the source object the fee applies to."""

    @overload
    def __init__(
        self,
        *,
        event_type: str,
        usage_type: Union[str, "_models.UsageType"],
        unit_aggregation: Optional[Union[Literal["count"], str]] = None,
        volume_field: Optional[str] = None,
        volume_aggregation: Optional[Union[Literal["sum"], str]] = None,
        billable_dimensions: Optional[list[str]] = None,
        source_reference_field: Optional[str] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
