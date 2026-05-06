# pylint: disable=too-many-lines
# coding=utf-8
# pylint: disable=useless-super-delegation

import datetime
import decimal
from typing import Any, Literal, Mapping, Optional, TYPE_CHECKING, Union, overload

from .._utils.model_base import Model as _Model, rest_field
from ._enums import SubscriptionStatus

if TYPE_CHECKING:
    from .. import _types, models as _models


class AccountContext(_Model):
    """AccountContext.

    :ivar account_id: The unique Credyt identifier for the platform account. Required.
    :vartype account_id: str
    :ivar environment: The environment mode (live or test). Required. Is either a Literal["live"]
     type or a Literal["test"] type.
    :vartype environment: str or str
    :ivar org_id: The organization ID associated with the account.
    :vartype org_id: str
    :ivar name: The account name.
    :vartype name: str
    """

    account_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique Credyt identifier for the platform account. Required."""
    environment: Literal["live", "test"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The environment mode (live or test). Required. Is either a Literal[\"live\"] type or a
     Literal[\"test\"] type."""
    org_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The organization ID associated with the account."""
    name: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The account name."""

    @overload
    def __init__(
        self,
        *,
        account_id: str,
        environment: Literal["live", "test"],
        org_id: Optional[str] = None,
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


class AddAssetRateRequest(_Model):
    """AddAssetRateRequest.

    :ivar source: The asset used to buy. Initially only currencies are supported. Required.
    :vartype source: str
    :ivar valid_from: The timestamp from which the rate applies. Defaults to the current time and
     closes the previous rate.
    :vartype valid_from: ~datetime.datetime
    :ivar valid_to: The timestamp to which the rate applies.
    :vartype valid_to: ~datetime.datetime
    :ivar rate: The buy rate, in the source asset, for one unit of the target asset. Required.
    :vartype rate: ~decimal.Decimal
    """

    source: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The asset used to buy. Initially only currencies are supported. Required."""
    valid_from: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The timestamp from which the rate applies. Defaults to the current time and closes the previous
     rate."""
    valid_to: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The timestamp to which the rate applies."""
    rate: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The buy rate, in the source asset, for one unit of the target asset. Required."""

    @overload
    def __init__(
        self,
        *,
        source: str,
        rate: decimal.Decimal,
        valid_from: Optional[datetime.datetime] = None,
        valid_to: Optional[datetime.datetime] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class AssetExchangeRate(_Model):
    """AssetExchangeRate.

    :ivar valid_from: The timestamp from which the rate applies. Required.
    :vartype valid_from: ~datetime.datetime
    :ivar valid_to: The timestamp to which the rate applies.
    :vartype valid_to: ~datetime.datetime
    :ivar rate:   Exchange rate (source -> asset): 1 unit of this asset = X units of source asset.
     E.g. 0.10 means 1 asset unit costs 0.10 source units. Required.
    :vartype rate: ~decimal.Decimal
    :ivar inverse_rate:   Inverse exchange (asset -> source): 1 unit of source asset = X units of
     this asset. E.g. 100 means 1 source unit buys 100 units.
    :vartype inverse_rate: ~decimal.Decimal
    """

    valid_from: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The timestamp from which the rate applies. Required."""
    valid_to: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The timestamp to which the rate applies."""
    rate: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Exchange rate (source -> asset): 1 unit of this asset = X units of source asset. E.g. 0.10
     means 1 asset unit costs 0.10 source units. Required."""
    inverse_rate: Optional[decimal.Decimal] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Inverse exchange (asset -> source): 1 unit of source asset = X units of this asset. E.g. 100
     means 1 source unit buys 100 units."""

    @overload
    def __init__(
        self,
        *,
        valid_from: datetime.datetime,
        rate: decimal.Decimal,
        valid_to: Optional[datetime.datetime] = None,
        inverse_rate: Optional[decimal.Decimal] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class AssetRates(_Model):
    """AssetRates.

    :ivar source: The source asset used to buy the target asset units. Required.
    :vartype source: str
    :ivar schedule: The rates for exchanging between the source asset and the target. Required.
    :vartype schedule: list[~credytapi.models.AssetExchangeRate]
    """

    source: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The source asset used to buy the target asset units. Required."""
    schedule: list["_models.AssetExchangeRate"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The rates for exchanging between the source asset and the target. Required."""

    @overload
    def __init__(
        self,
        *,
        source: str,
        schedule: list["_models.AssetExchangeRate"],
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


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
    :vartype usage_type: str or ~credytapi.models.UsageType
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


class ConnectedAccount(_Model):
    """ConnectedAccount.

    :ivar id: The unique Credyt identifier for the connected account. Required.
    :vartype id: str
    :ivar external_id: Your external identifier for the account.
    :vartype external_id: str
    :ivar name: The name of the account. Required.
    :vartype name: str
    :ivar created_at: The date and time the account was created. Required.
    :vartype created_at: ~datetime.datetime
    :ivar metadata: Additional metadata about the account.
    :vartype metadata: dict[str, str]
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique Credyt identifier for the connected account. Required."""
    external_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your external identifier for the account."""
    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the account. Required."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date and time the account was created. Required."""
    metadata: Optional[dict[str, str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Additional metadata about the account."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        name: str,
        created_at: datetime.datetime,
        external_id: Optional[str] = None,
        metadata: Optional[dict[str, str]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CostData(_Model):
    """CostData.

    :ivar id: Your unique ID for the cost record. Required.
    :vartype id: str
    :ivar vendor_id: The identifier for the vendor that this cost relates to. Required if
     ``vendor_external_id`` is omitted.
    :vartype vendor_id: str
    :ivar vendor_external_id: Your identifier for the vendor that this cost relates to. Required if
     ``vendor_id`` is omitted.
    :vartype vendor_external_id: str
    :ivar description: A description of the cost.
    :vartype description: str
    :ivar metadata: Additional metadata associated with the cost.
    :vartype metadata: dict[str, str or bool or int]
    :ivar units: The cost represented in units.
    :vartype units: int
    :ivar unit_price: The unit price of the units.
    :vartype unit_price: int
    :ivar input_volume: The cost represented by volume.
    :vartype input_volume: int
    :ivar volume_rate: The volume rate used.
    :vartype volume_rate: int
    :ivar package_size: Number of volume units per package.
    :vartype package_size: int
    :ivar amount: The total amount of the cost. Defaults to USD. Required.
    :vartype amount: int
    :ivar currency: The currency of the cost. Defaults to USD.
    :vartype currency: str
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your unique ID for the cost record. Required."""
    vendor_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The identifier for the vendor that this cost relates to. Required if ``vendor_external_id`` is
     omitted."""
    vendor_external_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your identifier for the vendor that this cost relates to. Required if ``vendor_id`` is omitted."""
    description: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A description of the cost."""
    metadata: Optional[dict[str, Union[str, bool, int]]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Additional metadata associated with the cost."""
    units: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The cost represented in units."""
    unit_price: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unit price of the units."""
    input_volume: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The cost represented by volume."""
    volume_rate: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The volume rate used."""
    package_size: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Number of volume units per package."""
    amount: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total amount of the cost. Defaults to USD. Required."""
    currency: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The currency of the cost. Defaults to USD."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        amount: int,
        vendor_id: Optional[str] = None,
        vendor_external_id: Optional[str] = None,
        description: Optional[str] = None,
        metadata: Optional[dict[str, Union[str, bool, int]]] = None,
        units: Optional[int] = None,
        unit_price: Optional[int] = None,
        input_volume: Optional[int] = None,
        volume_rate: Optional[int] = None,
        package_size: Optional[int] = None,
        currency: Optional[str] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateAccountRequest(_Model):
    """CreateAccountRequest.

    :ivar name: The name of the account. Required.
    :vartype name: str
    :ivar external_id: Your external identifier for the connected account. Must be unique across
     all accounts.
    :vartype external_id: str
    :ivar metadata: Additional metadata about the account.
    :vartype metadata: dict[str, str]
    """

    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the account. Required."""
    external_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your external identifier for the connected account. Must be unique across all accounts."""
    metadata: Optional[dict[str, str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Additional metadata about the account."""

    @overload
    def __init__(
        self,
        *,
        name: str,
        external_id: Optional[str] = None,
        metadata: Optional[dict[str, str]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateAccountResponse(_Model):
    """CreateAccountResponse.

    :ivar id: The unique Credyt identifier for the connected account. Required.
    :vartype id: str
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique Credyt identifier for the connected account. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateAdjustmentRequest(_Model):
    """Represents a request for an adjustment to an account's balance.

    :ivar transaction_id: The unique ID for the adjustment transaction. Requests with the same ID
     will be idempotent. Required.
    :vartype transaction_id: str
    :ivar account_name: The name of the account to make the adjustment against.
    :vartype account_name: str
    :ivar asset: The asset of the adjustment. Required.
    :vartype asset: str
    :ivar amount: The adjustment amount. Specify a positive amount to credit the account and a
     negative amount to debit the account. Required.
    :vartype amount: ~decimal.Decimal
    :ivar description: A description that will be displayed to the customer.
    :vartype description: str
    :ivar reason: The reason for the adjustment. Required. Known values are: "gift",
     "external_topup", "external_refund", and "other".
    :vartype reason: str or ~credytapi.models.AdjustmentReason
    :ivar effective_at: For credit adjustments, the UTC date and time when the generated credit
     grant will be effective from.
    :vartype effective_at: ~datetime.datetime
    :ivar expires_at: For credit adjustments, the UTC date and time when the generated credit grant
     will expire.
    :vartype expires_at: ~datetime.datetime
    :ivar metadata: Additional context about the adjustment.
    :vartype metadata: dict[str, str]
    """

    transaction_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique ID for the adjustment transaction. Requests with the same ID will be idempotent.
     Required."""
    account_name: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the account to make the adjustment against."""
    asset: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The asset of the adjustment. Required."""
    amount: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The adjustment amount. Specify a positive amount to credit the account and a negative amount to
     debit the account. Required."""
    description: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A description that will be displayed to the customer."""
    reason: Union[str, "_models.AdjustmentReason"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The reason for the adjustment. Required. Known values are: \"gift\", \"external_topup\",
     \"external_refund\", and \"other\"."""
    effective_at: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """For credit adjustments, the UTC date and time when the generated credit grant will be effective
     from."""
    expires_at: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """For credit adjustments, the UTC date and time when the generated credit grant will expire."""
    metadata: Optional[dict[str, str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Additional context about the adjustment."""

    @overload
    def __init__(
        self,
        *,
        transaction_id: str,
        asset: str,
        amount: decimal.Decimal,
        reason: Union[str, "_models.AdjustmentReason"],
        account_name: Optional[str] = None,
        description: Optional[str] = None,
        effective_at: Optional[datetime.datetime] = None,
        expires_at: Optional[datetime.datetime] = None,
        metadata: Optional[dict[str, str]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateAdjustmentResponse(_Model):
    """CreateAdjustmentResponse.

    :ivar id: Your unique ID for the adjustment transaction. Requests with the same ID will be
     idempotent. Required.
    :vartype id: str
    :ivar created_at: The UTC date and time that the transaction was created. Required.
    :vartype created_at: ~datetime.datetime
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your unique ID for the adjustment transaction. Requests with the same ID will be idempotent.
     Required."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time that the transaction was created. Required."""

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


class CreateAssetRequest(_Model):
    """CreateAssetRequest.

    :ivar code: The unique code of the asset. Required.
    :vartype code: str
    :ivar name: The external facing name of the asset. Required.
    :vartype name: str
    :ivar precision: The precision of the asset (number of decimal places).
    :vartype precision: int
    :ivar label: The customer-facing label for the asset. Defaults to the code.
    :vartype label: str
    :ivar symbol: The currency symbol for the asset when displaying amounts. Must be a single
     character or emoji.
    :vartype symbol: str
    :ivar rates: The starting exchange rates for the asset.
    :vartype rates: list[~credytapi.models.StartingExchangeRate]
    """

    code: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique code of the asset. Required."""
    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The external facing name of the asset. Required."""
    precision: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The precision of the asset (number of decimal places)."""
    label: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The customer-facing label for the asset. Defaults to the code."""
    symbol: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The currency symbol for the asset when displaying amounts. Must be a single character or emoji."""
    rates: Optional[list["_models.StartingExchangeRate"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The starting exchange rates for the asset."""

    @overload
    def __init__(
        self,
        *,
        code: str,
        name: str,
        precision: Optional[int] = None,
        label: Optional[str] = None,
        symbol: Optional[str] = None,
        rates: Optional[list["_models.StartingExchangeRate"]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateAssetResponse(_Model):
    """CreateAssetResponse.

    :ivar code: The unique code of the asset. Required.
    :vartype code: str
    :ivar created_at: The date and time the asset was created. Required.
    :vartype created_at: ~datetime.datetime
    """

    code: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique code of the asset. Required."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date and time the asset was created. Required."""

    @overload
    def __init__(
        self,
        *,
        code: str,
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


class CreateChargeRequest(_Model):
    """CreateChargeRequest.

    :ivar transaction_id: Your unique ID for the charge transaction. Requests with the same ID will
     be idempotent. Required.
    :vartype transaction_id: str
    :ivar account_name: The name of the account to make the adjustment against.
    :vartype account_name: str
    :ivar asset: The asset of the adjustment. Required.
    :vartype asset: str
    :ivar subject: The subject to which this charge relates. This allows for additional context to
     be shared within Credyt.
    :vartype subject: str
    :ivar description: A description that will be displayed to the customer.
    :vartype description: str
    :ivar metadata: Additional context about the charge.
    :vartype metadata: dict[str, str]
    :ivar input_units: The number of units used for calculation.
    :vartype input_units: int
    :ivar input_volume: The volume used for calculation.
    :vartype input_volume: int
    :ivar unit_price: The unit price for unit-based usage pricing.
    :vartype unit_price: int
    :ivar volume_rate: The rate for volume-based usage pricing.
    :vartype volume_rate: int
    :ivar package_size: Number of volume units per package.
    :vartype package_size: int
    :ivar amount: The charge amount. Required.
    :vartype amount: ~decimal.Decimal
    """

    transaction_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your unique ID for the charge transaction. Requests with the same ID will be idempotent.
     Required."""
    account_name: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the account to make the adjustment against."""
    asset: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The asset of the adjustment. Required."""
    subject: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The subject to which this charge relates. This allows for additional context to be shared
     within Credyt."""
    description: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A description that will be displayed to the customer."""
    metadata: Optional[dict[str, str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Additional context about the charge."""
    input_units: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of units used for calculation."""
    input_volume: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The volume used for calculation."""
    unit_price: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unit price for unit-based usage pricing."""
    volume_rate: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The rate for volume-based usage pricing."""
    package_size: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Number of volume units per package."""
    amount: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The charge amount. Required."""

    @overload
    def __init__(
        self,
        *,
        transaction_id: str,
        asset: str,
        amount: decimal.Decimal,
        account_name: Optional[str] = None,
        subject: Optional[str] = None,
        description: Optional[str] = None,
        metadata: Optional[dict[str, str]] = None,
        input_units: Optional[int] = None,
        input_volume: Optional[int] = None,
        unit_price: Optional[int] = None,
        volume_rate: Optional[int] = None,
        package_size: Optional[int] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateChargeResponse(_Model):
    """CreateChargeResponse."""


class CreateCustomerRequest(_Model):
    """CreateCustomerRequest.

    :ivar name: The name of the customer. Required.
    :vartype name: str
    :ivar external_id: Your external identifier for the customer account. Must be unique across all
     customers.
    :vartype external_id: str
    :ivar email: The customer's email address.
    :vartype email: str
    :ivar metadata: Additional metadata about the customer.
    :vartype metadata: dict[str, str]
    :ivar subscriptions: The customer's product subscriptions.
    :vartype subscriptions: list[~credytapi.models.CreateCustomerSubscription]
    :ivar external_accounts: External account mappings for the customer (currently only Stripe is
     supported).
    :vartype external_accounts: list[~credytapi.models.ExternalAccount]
    """

    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the customer. Required."""
    external_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your external identifier for the customer account. Must be unique across all customers."""
    email: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The customer's email address."""
    metadata: Optional[dict[str, str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Additional metadata about the customer."""
    subscriptions: Optional[list["_models.CreateCustomerSubscription"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The customer's product subscriptions."""
    external_accounts: Optional[list["_models.ExternalAccount"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """External account mappings for the customer (currently only Stripe is supported)."""

    @overload
    def __init__(
        self,
        *,
        name: str,
        external_id: Optional[str] = None,
        email: Optional[str] = None,
        metadata: Optional[dict[str, str]] = None,
        subscriptions: Optional[list["_models.CreateCustomerSubscription"]] = None,
        external_accounts: Optional[list["_models.ExternalAccount"]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateCustomerResponse(_Model):
    """CreateCustomerResponse.

    :ivar id: The unique Credyt identifier for the customer account. Required.
    :vartype id: str
    :ivar subscriptions: The created customer subscriptions. You should check the state of each
     subscription to determine if further action is required. Required.
    :vartype subscriptions: list[~credytapi.models.CustomerSubscription]
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique Credyt identifier for the customer account. Required."""
    subscriptions: list["_models.CustomerSubscription"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The created customer subscriptions. You should check the state of each subscription to
     determine if further action is required. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        subscriptions: list["_models.CustomerSubscription"],
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CreateCustomerSubscription(_Model):
    """CreateCustomerSubscription.

    :ivar starts_at: The start date of the subscription. Defaults to now().
    :vartype starts_at: ~datetime.datetime
    :ivar renews_at: The date the subscription renews. Leave empty for perpetual subscriptions.
    :vartype renews_at: ~datetime.datetime
    :ivar products: The products the customer is subscribing to. Required.
    :vartype products: list[~credytapi.models.CustomerSubscriptionProduct]
    :ivar return_url: The URL the customer is redirected to when successfully completing a payment
     form for a recurring subscription. Required for recurring subscriptions only.
    :vartype return_url: str
    :ivar failure_url: The URL the customer is redirected to on payment failure for a recurring
     subscription. Required for recurring subscriptions only.
    :vartype failure_url: str
    :ivar redirect_to: Whether to return the user to the return URL or the billing portal. Defaults
     to "return_url". Known values are: "return_url" and "portal".
    :vartype redirect_to: str or ~credytapi.models.RedirectionType
    """

    starts_at: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The start date of the subscription. Defaults to now()."""
    renews_at: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date the subscription renews. Leave empty for perpetual subscriptions."""
    products: list["_models.CustomerSubscriptionProduct"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The products the customer is subscribing to. Required."""
    return_url: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The URL the customer is redirected to when successfully completing a payment form for a
     recurring subscription. Required for recurring subscriptions only."""
    failure_url: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The URL the customer is redirected to on payment failure for a recurring subscription. Required
     for recurring subscriptions only."""
    redirect_to: Optional[Union[str, "_models.RedirectionType"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Whether to return the user to the return URL or the billing portal. Defaults to \"return_url\".
     Known values are: \"return_url\" and \"portal\"."""

    @overload
    def __init__(
        self,
        *,
        products: list["_models.CustomerSubscriptionProduct"],
        starts_at: Optional[datetime.datetime] = None,
        renews_at: Optional[datetime.datetime] = None,
        return_url: Optional[str] = None,
        failure_url: Optional[str] = None,
        redirect_to: Optional[Union[str, "_models.RedirectionType"]] = None,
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
    :vartype prices: list[~credytapi.models.UsageBasedPrice or ~credytapi.models.FixedPrice]
    :ivar entitlements: Right-to-use grants added as part of a bundle or promotion.
    :vartype entitlements: list[~credytapi.models.Entitlement]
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
    :vartype status: str or ~credytapi.models.ProductVersionStatus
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
    :vartype entitlements: list[~credytapi.models.Entitlement]
    :ivar prices: The product's pricing. Required.
    :vartype prices: list[~credytapi.models.UsageBasedPrice or ~credytapi.models.FixedPrice]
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
    :vartype status: str or ~credytapi.models.ProductVersionStatus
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


class CreditGrantItem(_Model):
    """Represents a credit grant associated with a wallet account.

    :ivar id: The unique ID of the credit grant. Required.
    :vartype id: str
    :ivar available: Available balance. Required.
    :vartype available: int
    :ivar effective_at: The UTC date and time that the credit grant is effective from. Required.
    :vartype effective_at: ~datetime.datetime
    :ivar expires_at: The UTC date and time that the credit grant expires. Required.
    :vartype expires_at: ~datetime.datetime
    :ivar purpose: The purpose of the credit grant. Required.
    :vartype purpose: str
    :ivar created_at: The UTC date and time the credit grant was created. Required.
    :vartype created_at: ~datetime.datetime
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique ID of the credit grant. Required."""
    available: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Available balance. Required."""
    effective_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time that the credit grant is effective from. Required."""
    expires_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time that the credit grant expires. Required."""
    purpose: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The purpose of the credit grant. Required."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time the credit grant was created. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        available: int,
        effective_at: datetime.datetime,
        expires_at: datetime.datetime,
        purpose: str,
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


class CursorPageWebhookEventListItem(_Model):
    """Cursor-based paged response of WebhookEventListItem.

    :ivar models: The current page of items. Required.
    :vartype models: list[~credytapi.models.WebhookEventListItem]
    :ivar pagination: Pagination metadata. Required.
    :vartype pagination: ~credytapi.models.CursorPaginationMetadata
    """

    models: list["_models.WebhookEventListItem"] = rest_field(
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
        models: list["_models.WebhookEventListItem"],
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


class CustomerSubscription(_Model):
    """CustomerSubscription.

    :ivar id: The unique Credyt identifier for the subscription. Required.
    :vartype id: str
    :ivar started_at: The date and time the subscription started.
    :vartype started_at: ~datetime.datetime
    :ivar renews_at: The date the subscription renews. Leave empty for perpetual subscriptions.
    :vartype renews_at: ~datetime.datetime
    :ivar status: The status of the subscription. Required. Known values are: "active", "inactive",
     "scheduled", and "action_required".
    :vartype status: str or ~credytapi.models.SubscriptionStatus
    :ivar products: The products the customer is subscribing to. Required.
    :vartype products: list[~credytapi.models.CustomerSubscriptionProduct]
    :ivar required_actions: Actions required to activate or reactivate the subscription.
    :vartype required_actions: list[~credytapi.models.RequiredSubscriptionAction]
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique Credyt identifier for the subscription. Required."""
    started_at: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date and time the subscription started."""
    renews_at: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date the subscription renews. Leave empty for perpetual subscriptions."""
    status: Union[str, "_models.SubscriptionStatus"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The status of the subscription. Required. Known values are: \"active\", \"inactive\",
     \"scheduled\", and \"action_required\"."""
    products: list["_models.CustomerSubscriptionProduct"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The products the customer is subscribing to. Required."""
    required_actions: Optional[list["_models.RequiredSubscriptionAction"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Actions required to activate or reactivate the subscription."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        status: Union[str, "_models.SubscriptionStatus"],
        products: list["_models.CustomerSubscriptionProduct"],
        started_at: Optional[datetime.datetime] = None,
        renews_at: Optional[datetime.datetime] = None,
        required_actions: Optional[list["_models.RequiredSubscriptionAction"]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CustomerSubscriptionProduct(_Model):
    """CustomerSubscriptionProduct.

    :ivar id: The unique identifier of the product to subscribe to. Must be specified if ``code``
     is null.
    :vartype id: str
    :ivar code: The unique code of the product to be subscribed to. Must be specified if ``id`` is
     null.
    :vartype code: str
    :ivar version: The version of the product to subscribe the customer. Defaults to the current
     "default" version. Is either a int type or a Literal["default"] type.
    :vartype version: int or str
    """

    id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier of the product to subscribe to. Must be specified if ``code`` is null."""
    code: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique code of the product to be subscribed to. Must be specified if ``id`` is null."""
    version: Optional[Union[int, Literal["default"]]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The version of the product to subscribe the customer. Defaults to the current \"default\"
     version. Is either a int type or a Literal[\"default\"] type."""

    @overload
    def __init__(
        self,
        *,
        id: Optional[str] = None,  # pylint: disable=redefined-builtin
        code: Optional[str] = None,
        version: Optional[Union[int, Literal["default"]]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class CustomerSummary(_Model):
    """Represents a customer.

    :ivar id: The unique Credyt identifier for the customer account. Required.
    :vartype id: str
    :ivar external_id: Your external identifier for the customer account.
    :vartype external_id: str
    :ivar name: The name of the customer. Required.
    :vartype name: str
    :ivar email: The customer's email address.
    :vartype email: str
    :ivar active_subscription_count: The number of active subscriptions for the customer. Required.
    :vartype active_subscription_count: int
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique Credyt identifier for the customer account. Required."""
    external_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your external identifier for the customer account."""
    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the customer. Required."""
    email: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The customer's email address."""
    active_subscription_count: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of active subscriptions for the customer. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        name: str,
        active_subscription_count: int,
        external_id: Optional[str] = None,
        email: Optional[str] = None,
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
    :vartype values_property: list[~credytapi.models.PriceValue]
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
    :vartype purpose: str or ~credytapi.models.EntitlementPurpose
    :ivar lifecycle: The lifecycle of the entitlements. Required.
    :vartype lifecycle: ~credytapi.models.EntitlementLifecycle
    :ivar accounting: How revenue is recorded for this entitlement.
    :vartype accounting: ~credytapi.models.EntitlementAccounting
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
    :vartype cost_basis: str or ~credytapi.models.CostBasis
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
    :vartype duration: str or ~credytapi.models.Interval
    :ivar duration_count: The number of duration units. A value of 2 with a month duration means 2
     months. Defaults to 1.
    :vartype duration_count: int
    :ivar refresh: Whether to refresh the entitlement when the duration ends. Leave null for
     one-off entitlement.
    :vartype refresh: ~credytapi.models.EntitlementRefresh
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
    :vartype strategy: str or ~credytapi.models.EntitlementRefreshStrategy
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


class EventFee(_Model):
    """EventFee.

    :ivar id: The unique identifier of the fee. Required.
    :vartype id: str
    :ivar product_id: The ID of the product to which the fee relates. Required.
    :vartype product_id: str
    :ivar product_code: The code of the product to which the fee relates. Required.
    :vartype product_code: str
    :ivar product_version: The version number of the product to which the fee relates. Required.
    :vartype product_version: int
    :ivar price_id: The ID of the price to which this fee relates. Required.
    :vartype price_id: str
    :ivar price_name: The name of the price to which the fee relates. Required.
    :vartype price_name: str
    :ivar currency: The billing currency. Required.
    :vartype currency: str
    :ivar dimensions: The dimensions that were matched.
    :vartype dimensions: dict[str, str]
    :ivar usage_type: How usage was measured. Required. Known values are: "unit", "volume",
     "unit_and_volume", and "custom".
    :vartype usage_type: str or ~credytapi.models.UsageType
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

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique identifier of the fee. Required."""
    product_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The ID of the product to which the fee relates. Required."""
    product_code: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The code of the product to which the fee relates. Required."""
    product_version: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The version number of the product to which the fee relates. Required."""
    price_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The ID of the price to which this fee relates. Required."""
    price_name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the price to which the fee relates. Required."""
    currency: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The billing currency. Required."""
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
        id: str,  # pylint: disable=redefined-builtin
        product_id: str,
        product_code: str,
        product_version: int,
        price_id: str,
        price_name: str,
        currency: str,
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


class ExternalAccount(_Model):
    """ExternalAccount.

    :ivar provider: The name of the provider where the external account is held. Required.
    :vartype provider: str
    :ivar provider_id: The providers identifier for the customer. Required.
    :vartype provider_id: str
    """

    provider: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the provider where the external account is held. Required."""
    provider_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The providers identifier for the customer. Required."""

    @overload
    def __init__(
        self,
        *,
        provider: str,
        provider_id: str,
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
    :vartype values_property: list[~credytapi.models.FixedPriceValue]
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
    :vartype pricing_model: str or ~credytapi.models.PricingModel
    :ivar tiering: Tiering rules if pricing model is tiered or bulk.
    :vartype tiering: ~credytapi.models.Tiering
    :ivar collection: How and when the charge is collected. Is either a BalanceCollection type or a
     InvoiceCollection type.
    :vartype collection: ~credytapi.models.BalanceCollection or ~credytapi.models.InvoiceCollection
    :ivar funding_destination: Where the funds are collected, e.g. a wallet or custom credit
     account.
    :vartype funding_destination: ~credytapi.models.FundingDestination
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
    :vartype pricing_model: str or ~credytapi.models.PricingModel
    :ivar tiering: Tiering rules if pricing model is tiered or bulk.
    :vartype tiering: ~credytapi.models.Tiering
    :ivar collection: How and when the charge is collected. Is either a BalanceCollection type or a
     InvoiceCollection type.
    :vartype collection: ~credytapi.models.BalanceCollection or ~credytapi.models.InvoiceCollection
    :ivar funding_destination: Where the funds are collected, e.g. a wallet or custom credit
     account.
    :vartype funding_destination: ~credytapi.models.FundingDestination
    :ivar type: Required. Default value is "fixed".
    :vartype type: str
    :ivar billing_model: Defines the billing cadence or nature of the charge. Required. Is either a
     OneTimeBilling type or a RecurringBilling type.
    :vartype billing_model: ~credytapi.models.OneTimeBilling or ~credytapi.models.RecurringBilling
    :ivar pricing: Fixed price in a fiat currency. Required.
    :vartype pricing: list[~credytapi.models.FixedAssetPricing]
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


class WalletAccountSummary(_Model):
    """Provides a summary of a wallet asset account.

    :ivar id: The ID of the account within the wallet. Required.
    :vartype id: str
    :ivar name: The name of the account. Required.
    :vartype name: str
    :ivar asset: The currency of asset the account holds. Required. Is one of the following types:
     str
    :vartype asset: str or str
    :ivar available: The available balance. Required.
    :vartype available: ~decimal.Decimal
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The ID of the account within the wallet. Required."""
    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the account. Required."""
    asset: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The currency of asset the account holds. Required. Is one of the following types: str"""
    available: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The available balance. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        name: str,
        asset: str,
        available: decimal.Decimal,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class GetAccountDetailsResponse(WalletAccountSummary):
    """GetAccountDetailsResponse.

    :ivar id: The ID of the account within the wallet. Required.
    :vartype id: str
    :ivar name: The name of the account. Required.
    :vartype name: str
    :ivar asset: The currency of asset the account holds. Required. Is one of the following types:
     str
    :vartype asset: str or str
    :ivar available: The available balance. Required.
    :vartype available: ~decimal.Decimal
    :ivar pending_in: Pending incoming transactions. Required.
    :vartype pending_in: ~decimal.Decimal
    :ivar pending_out: Pending outgoing transactions. Required.
    :vartype pending_out: ~decimal.Decimal
    """

    pending_in: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Pending incoming transactions. Required."""
    pending_out: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Pending outgoing transactions. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        name: str,
        asset: str,
        available: decimal.Decimal,
        pending_in: decimal.Decimal,
        pending_out: decimal.Decimal,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class GetAssetResponse(_Model):
    """GetAssetResponse.

    :ivar code: The unique code of the asset. Required.
    :vartype code: str
    :ivar name: The external facing name of the asset. Required.
    :vartype name: str
    :ivar precision: The precision of the asset (number of decimal places).
    :vartype precision: int
    :ivar label: The customer-facing label for the asset. Defaults to the code.
    :vartype label: str
    :ivar symbol: The currency symbol for the asset when displaying amounts. Must be a single
     character or emoji.
    :vartype symbol: str
    :ivar rates: The exchange rates for the asset, the most recent first.
    :vartype rates: list[~credytapi.models.AssetRates]
    :ivar created_at: The date and time the asset was created. Required.
    :vartype created_at: ~datetime.datetime
    """

    code: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique code of the asset. Required."""
    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The external facing name of the asset. Required."""
    precision: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The precision of the asset (number of decimal places)."""
    label: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The customer-facing label for the asset. Defaults to the code."""
    symbol: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The currency symbol for the asset when displaying amounts. Must be a single character or emoji."""
    rates: Optional[list["_models.AssetRates"]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The exchange rates for the asset, the most recent first."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date and time the asset was created. Required."""

    @overload
    def __init__(
        self,
        *,
        code: str,
        name: str,
        created_at: datetime.datetime,
        precision: Optional[int] = None,
        label: Optional[str] = None,
        symbol: Optional[str] = None,
        rates: Optional[list["_models.AssetRates"]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class GetCustomerResponse(CustomerSummary):
    """GetCustomerResponse.

    :ivar id: The unique Credyt identifier for the customer account. Required.
    :vartype id: str
    :ivar external_id: Your external identifier for the customer account.
    :vartype external_id: str
    :ivar name: The name of the customer. Required.
    :vartype name: str
    :ivar email: The customer's email address.
    :vartype email: str
    :ivar active_subscription_count: The number of active subscriptions for the customer. Required.
    :vartype active_subscription_count: int
    :ivar created_at: The date and time the customer was created. Required.
    :vartype created_at: ~datetime.datetime
    :ivar metadata: Additional metadata about the customer.
    :vartype metadata: dict[str, str]
    :ivar subscriptions: The customer's product subscriptions.
    :vartype subscriptions: list[~credytapi.models.CustomerSubscription]
    :ivar external_accounts: The customer's external account mappings.
    :vartype external_accounts: list[~credytapi.models.ExternalAccount]
    """

    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The date and time the customer was created. Required."""
    metadata: Optional[dict[str, str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Additional metadata about the customer."""
    subscriptions: Optional[list["_models.CustomerSubscription"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The customer's product subscriptions."""
    external_accounts: Optional[list["_models.ExternalAccount"]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The customer's external account mappings."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        name: str,
        active_subscription_count: int,
        created_at: datetime.datetime,
        external_id: Optional[str] = None,
        email: Optional[str] = None,
        metadata: Optional[dict[str, str]] = None,
        subscriptions: Optional[list["_models.CustomerSubscription"]] = None,
        external_accounts: Optional[list["_models.ExternalAccount"]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class GetEventResponse(_Model):
    """GetEventResponse.

    :ivar id: Your unique ID for the usage record. Requests with the same ID will be idempotent.
     Required.
    :vartype id: str
    :ivar event_type: The type of event. Required.
    :vartype event_type: str
    :ivar occurred_at: The UTC date and time that the event occurred. Historical events must be
     within the acceptable grace period. Required.
    :vartype occurred_at: ~datetime.datetime
    :ivar subject: The subject to which this usage event relates. This allows for additional
     context to be shared within Credyt.
    :vartype subject: str
    :ivar description: A description of the user that will be displayed to the customer.
    :vartype description: str
    :ivar data: Additional data associated with the event that may be used as part of pricing
     calculations to provide additional context.
    :vartype data: dict[str, str or bool or int]
    :ivar costs: The costs from the vendor associated with this event.
    :vartype costs: list[~credytapi.models.CostData]
    :ivar customer_id: Required.
    :vartype customer_id: str
    :ivar created_at: The UTC date and time that the event was submitted to Credyt. Required.
    :vartype created_at: ~datetime.datetime
    :ivar fees: The fees resulting from the usage event. Required.
    :vartype fees: list[~credytapi.models.EventFee]
    :ivar stats: The profitability stats for the usage event.
    :vartype stats: ~credytapi.models.ProfitabilityStats
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your unique ID for the usage record. Requests with the same ID will be idempotent. Required."""
    event_type: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The type of event. Required."""
    occurred_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time that the event occurred. Historical events must be within the acceptable
     grace period. Required."""
    subject: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The subject to which this usage event relates. This allows for additional context to be shared
     within Credyt."""
    description: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A description of the user that will be displayed to the customer."""
    data: Optional[dict[str, Union[str, bool, int]]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Additional data associated with the event that may be used as part of pricing calculations to
     provide additional context."""
    costs: Optional[list["_models.CostData"]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The costs from the vendor associated with this event."""
    customer_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Required."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time that the event was submitted to Credyt. Required."""
    fees: list["_models.EventFee"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The fees resulting from the usage event. Required."""
    stats: Optional["_models.ProfitabilityStats"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The profitability stats for the usage event."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        event_type: str,
        occurred_at: datetime.datetime,
        customer_id: str,
        created_at: datetime.datetime,
        fees: list["_models.EventFee"],
        subject: Optional[str] = None,
        description: Optional[str] = None,
        data: Optional[dict[str, Union[str, bool, int]]] = None,
        costs: Optional[list["_models.CostData"]] = None,
        stats: Optional["_models.ProfitabilityStats"] = None,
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
    :vartype default_version: ~credytapi.models.GetProductResponseDefaultVersion
    :ivar versions: The product's versions, sorted by newest first. Required.
    :vartype versions: list[~credytapi.models.ProductVersionReference]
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
    :vartype entitlements: list[~credytapi.models.Entitlement]
    :ivar prices: The default version's pricing. Required.
    :vartype prices: list[~credytapi.models.UsageBasedPrice or ~credytapi.models.FixedPrice]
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
    :vartype prices: list[~credytapi.models.UsageBasedPrice or ~credytapi.models.FixedPrice]
    :ivar entitlements: Right-to-use grants added as part of a bundle or promotion. Required.
    :vartype entitlements: list[~credytapi.models.Entitlement]
    :ivar status: The status of the product. Required. Known values are: "draft", "published", and
     "archived".
    :vartype status: str or ~credytapi.models.ProductVersionStatus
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


class GetTopUpResponse(_Model):
    """GetTopUpResponse.

    :ivar id: The unique Credyt identifier for the top-up. Required.
    :vartype id: str
    :ivar customer_id: The ID of the customer. Required.
    :vartype customer_id: str
    :ivar amount: The top-up amount in the major currency unit. Required.
    :vartype amount: ~decimal.Decimal
    :ivar currency: The currency of the top-up. Required.
    :vartype currency: str
    :ivar destination: The destination wallet account to top-up.
    :vartype destination: ~credytapi.models.TopUpDestination
    :ivar status: The status of the top-up. Required. Known values are: "initiated", "pending",
     "succeeded", "failed", and "expired".
    :vartype status: str or ~credytapi.models.TopUpStatus
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique Credyt identifier for the top-up. Required."""
    customer_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The ID of the customer. Required."""
    amount: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The top-up amount in the major currency unit. Required."""
    currency: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The currency of the top-up. Required."""
    destination: Optional["_models.TopUpDestination"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The destination wallet account to top-up."""
    status: Union[str, "_models.TopUpStatus"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The status of the top-up. Required. Known values are: \"initiated\", \"pending\",
     \"succeeded\", \"failed\", and \"expired\"."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        customer_id: str,
        amount: decimal.Decimal,
        currency: str,
        status: Union[str, "_models.TopUpStatus"],
        destination: Optional["_models.TopUpDestination"] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class GetTransactionResponse(_Model):
    """GetTransactionResponse.

    :ivar id: The unique ID of the adjustment transaction. Required.
    :vartype id: str
    :ivar type: The type of transaction. Required. Known values are: "adjustment" and "fee".
    :vartype type: str or ~credytapi.models.TransactionType
    :ivar account_id: The ID of the account the transaction was executed against. Required.
    :vartype account_id: str
    :ivar asset: The asset of the adjustment. Required.
    :vartype asset: str
    :ivar amount: The transaction amount. Required.
    :vartype amount: ~decimal.Decimal
    :ivar description: A description that will be displayed to the customer.
    :vartype description: str
    :ivar metadata: Additional context about the transaction.
    :vartype metadata: dict[str, str]
    :ivar created_at: The UTC date and time that the transaction was created. Required.
    :vartype created_at: ~datetime.datetime
    :ivar executed_at: The UTC data and time that the transaction was executed, if not pending.
    :vartype executed_at: ~datetime.datetime
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique ID of the adjustment transaction. Required."""
    type: Union[str, "_models.TransactionType"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The type of transaction. Required. Known values are: \"adjustment\" and \"fee\"."""
    account_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The ID of the account the transaction was executed against. Required."""
    asset: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The asset of the adjustment. Required."""
    amount: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The transaction amount. Required."""
    description: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A description that will be displayed to the customer."""
    metadata: Optional[dict[str, str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Additional context about the transaction."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time that the transaction was created. Required."""
    executed_at: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC data and time that the transaction was executed, if not pending."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        type: Union[str, "_models.TransactionType"],
        account_id: str,
        asset: str,
        amount: decimal.Decimal,
        created_at: datetime.datetime,
        description: Optional[str] = None,
        metadata: Optional[dict[str, str]] = None,
        executed_at: Optional[datetime.datetime] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class GetWalletResponse(_Model):
    """GetWalletResponse.

    :ivar accounts: The asset accounts within the customer's wallet. Required.
    :vartype accounts: list[~credytapi.models.WalletAccountSummary]
    """

    accounts: list["_models.WalletAccountSummary"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The asset accounts within the customer's wallet. Required."""

    @overload
    def __init__(
        self,
        *,
        accounts: list["_models.WalletAccountSummary"],
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class InitiateTopUpRequest(_Model):
    """InitiateTopUpRequest.

    :ivar customer_id: The ID of the customer to top-up. Required.
    :vartype customer_id: str
    :ivar amount: The amount to top-up in the major currency unit. Required.
    :vartype amount: ~decimal.Decimal
    :ivar currency: The currency of the top-up. Required.
    :vartype currency: str
    :ivar description: A customer-facing description of the top-up.
    :vartype description: str
    :ivar destination: The destination wallet account to top-up. If not provided the top-up will go
     to the customer's default wallet account in the top-up currency.
    :vartype destination: ~credytapi.models.TopUpDestination
    :ivar credit_expires_at: For credit top-ups, the UTC date and time when the generated credit
     grant will expire.
    :vartype credit_expires_at: ~datetime.datetime
    :ivar return_url: The URL the customer is redirected to when returning to your site from the
     billing portal. Required.
    :vartype return_url: str
    :ivar failure_url: The URL the customer is redirected to when a failure occurs. Required.
    :vartype failure_url: str
    :ivar metadata: Additional metadata about the top-up.
    :vartype metadata: dict[str, str]
    """

    customer_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The ID of the customer to top-up. Required."""
    amount: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The amount to top-up in the major currency unit. Required."""
    currency: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The currency of the top-up. Required."""
    description: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A customer-facing description of the top-up."""
    destination: Optional["_models.TopUpDestination"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The destination wallet account to top-up. If not provided the top-up will go to the customer's
     default wallet account in the top-up currency."""
    credit_expires_at: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """For credit top-ups, the UTC date and time when the generated credit grant will expire."""
    return_url: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The URL the customer is redirected to when returning to your site from the billing portal.
     Required."""
    failure_url: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The URL the customer is redirected to when a failure occurs. Required."""
    metadata: Optional[dict[str, str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Additional metadata about the top-up."""

    @overload
    def __init__(
        self,
        *,
        customer_id: str,
        amount: decimal.Decimal,
        currency: str,
        return_url: str,
        failure_url: str,
        description: Optional[str] = None,
        destination: Optional["_models.TopUpDestination"] = None,
        credit_expires_at: Optional[datetime.datetime] = None,
        metadata: Optional[dict[str, str]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class InitiateTopUpResponse(_Model):
    """InitiateTopUpResponse.

    :ivar id: The unique Credyt identifier for the top-up. Required.
    :vartype id: str
    :ivar status: The status of the top-up. Required. Known values are: "initiated", "pending",
     "succeeded", "failed", and "expired".
    :vartype status: str or ~credytapi.models.TopUpStatus
    :ivar redirect_url: The URL to redirect the customer to complete the top-up. Required.
    :vartype redirect_url: str
    :ivar created_at: The UTC date and time that the top-up was created. Required.
    :vartype created_at: ~datetime.datetime
    :ivar expires_at: The UTC date and time that the top-up link expires. Required.
    :vartype expires_at: ~datetime.datetime
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique Credyt identifier for the top-up. Required."""
    status: Union[str, "_models.TopUpStatus"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The status of the top-up. Required. Known values are: \"initiated\", \"pending\",
     \"succeeded\", \"failed\", and \"expired\"."""
    redirect_url: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The URL to redirect the customer to complete the top-up. Required."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time that the top-up was created. Required."""
    expires_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time that the top-up link expires. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        status: Union[str, "_models.TopUpStatus"],
        redirect_url: str,
        created_at: datetime.datetime,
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


class ItemsWebhookDestinationWithoutSecret(_Model):
    """Items response of WebhookDestinationWithoutSecret.

    :ivar items_property: The current page of items. Required.
    :vartype items_property: list[~credytapi.models.WebhookDestinationWithoutSecret]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    """

    items_property: list["_models.WebhookDestinationWithoutSecret"] = rest_field(
        name="items", visibility=["read", "create", "update", "delete", "query"], original_tsp_name="items"
    )
    """The current page of items. Required."""
    total_count: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total count of items. Required."""

    @overload
    def __init__(
        self,
        *,
        items_property: list["_models.WebhookDestinationWithoutSecret"],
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


class ListAssetsItem(_Model):
    """ListAssetsItem.

    :ivar code: The unique code of the asset. Required.
    :vartype code: str
    :ivar name: The external facing name of the asset. Required.
    :vartype name: str
    """

    code: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The unique code of the asset. Required."""
    name: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The external facing name of the asset. Required."""

    @overload
    def __init__(
        self,
        *,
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


class ListEventsItem(_Model):
    """ListEventsItem.

    :ivar id: Your unique ID for the usage record. Requests with the same ID will be idempotent.
     Required.
    :vartype id: str
    :ivar customer_id: Required.
    :vartype customer_id: str
    :ivar external_id: Required.
    :vartype external_id: str
    :ivar event_type: The type of event. Required.
    :vartype event_type: str
    :ivar subject: The subject to which this usage event relates. This allows for additional
     context to be shared within Credyt.
    :vartype subject: str
    :ivar description: A description of the user that will be displayed to the customer.
    :vartype description: str
    :ivar occurred_at: The UTC date and time that the event occurred. Historical events must be
     within the acceptable grace period. Required.
    :vartype occurred_at: ~datetime.datetime
    :ivar created_at: The UTC date and time that the event was submitted to Credyt. Required.
    :vartype created_at: ~datetime.datetime
    :ivar total_fees: The total amount of fees generated from this event.
    :vartype total_fees: int
    :ivar fee_currency: The currency of the fees.
    :vartype fee_currency: str
    :ivar has_fees: Whether this event has any fees associated with it. Required.
    :vartype has_fees: bool
    :ivar stats: The profitability stats for the usage event.
    :vartype stats: ~credytapi.models.ProfitabilityStats
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your unique ID for the usage record. Requests with the same ID will be idempotent. Required."""
    customer_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Required."""
    external_id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Required."""
    event_type: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The type of event. Required."""
    subject: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The subject to which this usage event relates. This allows for additional context to be shared
     within Credyt."""
    description: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A description of the user that will be displayed to the customer."""
    occurred_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time that the event occurred. Historical events must be within the acceptable
     grace period. Required."""
    created_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time that the event was submitted to Credyt. Required."""
    total_fees: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total amount of fees generated from this event."""
    fee_currency: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The currency of the fees."""
    has_fees: bool = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Whether this event has any fees associated with it. Required."""
    stats: Optional["_models.ProfitabilityStats"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The profitability stats for the usage event."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        customer_id: str,
        external_id: str,
        event_type: str,
        occurred_at: datetime.datetime,
        created_at: datetime.datetime,
        has_fees: bool,
        subject: Optional[str] = None,
        description: Optional[str] = None,
        total_fees: Optional[int] = None,
        fee_currency: Optional[str] = None,
        stats: Optional["_models.ProfitabilityStats"] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class OneTimeBilling(_Model):
    """Represents a price that is billed once during the subscription period.

    :ivar type: Required. Default value is "one_time".
    :vartype type: str
    :ivar one_time: The one-time billing configuration. Required.
    :vartype one_time: ~credytapi.models.OneTimeBillingOneTime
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

    items_property: list["_models.ConnectedAccount"] = rest_field(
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
        items_property: list["_models.ConnectedAccount"],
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
    :vartype items_property: list[~credytapi.models.CreditGrantItem]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    :ivar limit: The number of items to return. Required.
    :vartype limit: int
    :ivar offset: The number of items to offset. Required.
    :vartype offset: int
    """

    items_property: list["_models.CreditGrantItem"] = rest_field(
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
        items_property: list["_models.CreditGrantItem"],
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

    items_property: list["_models.CustomerSummary"] = rest_field(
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
        items_property: list["_models.CustomerSummary"],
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
    :vartype items_property: list[~credytapi.models.GetProductDataResponse]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    :ivar limit: The number of items to return. Required.
    :vartype limit: int
    :ivar offset: The number of items to offset. Required.
    :vartype offset: int
    """

    items_property: list["_models.GetProductDataResponse"] = rest_field(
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
        items_property: list["_models.GetProductDataResponse"],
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

    items_property: list["_models.ListAssetsItem"] = rest_field(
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
        items_property: list["_models.ListAssetsItem"],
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

    items_property: list["_models.ListEventsItem"] = rest_field(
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
        items_property: list["_models.ListEventsItem"],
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
    :vartype items_property: list[~credytapi.models.ProductSubscriberResponse]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    :ivar limit: The number of items to return. Required.
    :vartype limit: int
    :ivar offset: The number of items to offset. Required.
    :vartype offset: int
    """

    items_property: list["_models.ProductSubscriberResponse"] = rest_field(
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
        items_property: list["_models.ProductSubscriberResponse"],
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
    :vartype items_property: list[~credytapi.models.VendorSummary]
    :ivar total_count: The total count of items. Required.
    :vartype total_count: int
    :ivar limit: The number of items to return. Required.
    :vartype limit: int
    :ivar offset: The number of items to offset. Required.
    :vartype offset: int
    """

    items_property: list["_models.VendorSummary"] = rest_field(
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
        items_property: list["_models.VendorSummary"],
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


class ProblemDetails(_Model):
    """RFC 7807-compatible problem details object. Use as the body for error responses with media type
    ``application/problem+json``. See: `https://datatracker.ietf.org/doc/html/rfc7807
    <https://datatracker.ietf.org/doc/html/rfc7807>`_.

    :ivar type: A URI reference that identifies the problem type. When dereferenced, it should
     provide human-readable documentation.
    :vartype type: str
    :ivar title: A short, human-readable summary of the problem type. Should not change from
     occurrence to occurrence.
    :vartype title: str
    :ivar status: The HTTP status code generated by the origin server for this occurrence of the
     problem.
    :vartype status: int
    :ivar detail: A human-readable explanation specific to this occurrence of the problem.
    :vartype detail: str
    :ivar instance: A URI reference that identifies the specific occurrence of the problem. It may
     yield further information if dereferenced.
    :vartype instance: str
    """

    type: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A URI reference that identifies the problem type. When dereferenced, it should provide
     human-readable documentation."""
    title: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A short, human-readable summary of the problem type. Should not change from occurrence to
     occurrence."""
    status: Optional[int] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The HTTP status code generated by the origin server for this occurrence of the problem."""
    detail: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A human-readable explanation specific to this occurrence of the problem."""
    instance: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A URI reference that identifies the specific occurrence of the problem. It may yield further
     information if dereferenced."""

    @overload
    def __init__(
        self,
        *,
        type: Optional[str] = None,
        title: Optional[str] = None,
        status: Optional[int] = None,
        detail: Optional[str] = None,
        instance: Optional[str] = None,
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
    :vartype status: str or ~credytapi.models.ProductVersionStatus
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


class ProfitabilityStats(_Model):
    """ProfitabilityStats.

    :ivar gross_revenue: The total gross revenue from the event. Required.
    :vartype gross_revenue: int
    :ivar total_costs: The total costs from the event. Required.
    :vartype total_costs: int
    :ivar net_revenue: The net revenue from the event. Required.
    :vartype net_revenue: int
    :ivar margin: The margin percentage from the event. Required.
    :vartype margin: int
    :ivar currency: The currency used for the calculations. Required.
    :vartype currency: str
    """

    gross_revenue: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total gross revenue from the event. Required."""
    total_costs: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The total costs from the event. Required."""
    net_revenue: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The net revenue from the event. Required."""
    margin: int = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The margin percentage from the event. Required."""
    currency: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The currency used for the calculations. Required."""

    @overload
    def __init__(
        self,
        *,
        gross_revenue: int,
        total_costs: int,
        net_revenue: int,
        margin: int,
        currency: str,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class QuoteAssetRequest(_Model):
    """QuoteAssetRequest.

    :ivar source: The asset used to buy. Initially only currencies are supported. Required.
    :vartype source: str
    :ivar amount: The number of units of the source asset to exchange. Required.
    :vartype amount: ~decimal.Decimal
    :ivar exchange_at: The point in time to perform the exchange. Defaults to now(). Supports
     historic dates.
    :vartype exchange_at: ~datetime.datetime
    """

    source: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The asset used to buy. Initially only currencies are supported. Required."""
    amount: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of units of the source asset to exchange. Required."""
    exchange_at: Optional[datetime.datetime] = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The point in time to perform the exchange. Defaults to now(). Supports historic dates."""

    @overload
    def __init__(
        self,
        *,
        source: str,
        amount: decimal.Decimal,
        exchange_at: Optional[datetime.datetime] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class QuoteAssetResponse(_Model):
    """QuoteAssetResponse.

    :ivar source: The asset used to buy. Required.
    :vartype source: str
    :ivar source_amount: The number of units of the source asset to exchange. Required.
    :vartype source_amount: ~decimal.Decimal
    :ivar destination: The code of the destination asset. Required. Is one of the following types:
     str
    :vartype destination: str or str
    :ivar destination_amount: The source amount converted at the quoted rate. Required.
    :vartype destination_amount: ~decimal.Decimal
    :ivar rate:   Exchange rate (source -> asset): 1 unit of this asset = X units of source asset.
     E.g. 0.10 means 1 asset unit costs 0.10 source units. Required.
    :vartype rate: ~decimal.Decimal
    :ivar inverse_rate:   Inverse exchange (asset -> source): 1 unit of source asset = X units of
     this asset. E.g. 100 means 1 source unit buys 100 units.
    :vartype inverse_rate: ~decimal.Decimal
    """

    source: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The asset used to buy. Required."""
    source_amount: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The number of units of the source asset to exchange. Required."""
    destination: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The code of the destination asset. Required. Is one of the following types: str"""
    destination_amount: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The source amount converted at the quoted rate. Required."""
    rate: decimal.Decimal = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Exchange rate (source -> asset): 1 unit of this asset = X units of source asset. E.g. 0.10
     means 1 asset unit costs 0.10 source units. Required."""
    inverse_rate: Optional[decimal.Decimal] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Inverse exchange (asset -> source): 1 unit of source asset = X units of this asset. E.g. 100
     means 1 source unit buys 100 units."""

    @overload
    def __init__(
        self,
        *,
        source: str,
        source_amount: decimal.Decimal,
        destination: str,
        destination_amount: decimal.Decimal,
        rate: decimal.Decimal,
        inverse_rate: Optional[decimal.Decimal] = None,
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
    :vartype recurring: ~credytapi.models.RecurringBillingRecurring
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
    :vartype interval: str or ~credytapi.models.Interval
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


class RequiredSubscriptionAction(_Model):
    """RequiredSubscriptionAction.

    :ivar type: The type of action required to activate or reactivate the subscription. Required.
     Known values are: "payment" and "payment_method".
    :vartype type: str or ~credytapi.models.RequiredActionType
    :ivar redirect_url: The URL to redirect the customer to in order to resolve the required
     action. Required.
    :vartype redirect_url: str
    """

    type: Union[str, "_models.RequiredActionType"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The type of action required to activate or reactivate the subscription. Required. Known values
     are: \"payment\" and \"payment_method\"."""
    redirect_url: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The URL to redirect the customer to in order to resolve the required action. Required."""

    @overload
    def __init__(
        self,
        *,
        type: Union[str, "_models.RequiredActionType"],
        redirect_url: str,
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

    events: list["_models.UsageEvent"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The usage events. Required."""

    @overload
    def __init__(
        self,
        *,
        events: list["_models.UsageEvent"],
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
    :vartype fees: list[~credytapi.models.CalculatedFee]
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


class StartingExchangeRate(_Model):
    """StartingExchangeRate.

    :ivar source: The source asset used to buy the target asset. Required.
    :vartype source: str
    :ivar rate:   Exchange rate (source -> asset): 1 unit of this asset = X units of source asset.
     Must be specified if ``inverse_rate`` is omitted. E.g. 0.10 means 1 asset unit costs 0.10
     source units.
    :vartype rate: ~decimal.Decimal
    :ivar inverse_rate:   Inverse exchange (asset -> source): 1 unit of source asset = X units of
     this asset. Must be specified if ``rate`` is omitted. E.g. 100 means 1 source unit buys 100
     units.
    :vartype inverse_rate: ~decimal.Decimal
    """

    source: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The source asset used to buy the target asset. Required."""
    rate: Optional[decimal.Decimal] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Exchange rate (source -> asset): 1 unit of this asset = X units of source asset. Must be
     specified if ``inverse_rate`` is omitted. E.g. 0.10 means 1 asset unit costs 0.10 source units."""
    inverse_rate: Optional[decimal.Decimal] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Inverse exchange (asset -> source): 1 unit of source asset = X units of this asset. Must be
     specified if ``rate`` is omitted. E.g. 100 means 1 source unit buys 100 units."""

    @overload
    def __init__(
        self,
        *,
        source: str,
        rate: Optional[decimal.Decimal] = None,
        inverse_rate: Optional[decimal.Decimal] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class TestWebhookResponse(_Model):
    """Response for testing a webhook destination.

    :ivar id: The ID of the test event that was created. Required.
    :vartype id: str
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The ID of the test event that was created. Required."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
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
    :vartype basis: str or ~credytapi.models.TierBasis
    :ivar period: Cadence for resetting tiers. Defaults to billing cadence for recurring payments.
     Known values are: "lifetime", "monthly", "quarterly", "yearly", and "custom".
    :vartype period: str or ~credytapi.models.TierCadence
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


class TopUpDestination(_Model):
    """TopUpDestination.

    :ivar account_name: The name of the wallet account to top-up. Defaults to ``default``.
    :vartype account_name: str
    :ivar asset: The asset of the wallet account to top-up. Defaults to the currency of the top-up.
     Required. Is one of the following types: str
    :vartype asset: str or str
    :ivar exchange_rate: The exchange rate to use when converting the top-up amount to a customer
     wallet asset. Defaults to the custom asset's configured exchange rate.
    :vartype exchange_rate: ~decimal.Decimal
    """

    account_name: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the wallet account to top-up. Defaults to ``default``."""
    asset: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The asset of the wallet account to top-up. Defaults to the currency of the top-up. Required. Is
     one of the following types: str"""
    exchange_rate: Optional[decimal.Decimal] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The exchange rate to use when converting the top-up amount to a customer wallet asset. Defaults
     to the custom asset's configured exchange rate."""

    @overload
    def __init__(
        self,
        *,
        asset: str,
        account_name: Optional[str] = None,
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


class UpdateCustomerRequest(_Model):
    """UpdateCustomerRequest.

    :ivar name: The name of the customer.
    :vartype name: str
    :ivar external_id: Your external identifier for the customer account. Must be unique across all
     customers.
    :vartype external_id: str
    :ivar email: The customer's email address.
    :vartype email: str
    """

    name: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The name of the customer."""
    external_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your external identifier for the customer account. Must be unique across all customers."""
    email: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The customer's email address."""

    @overload
    def __init__(
        self,
        *,
        name: Optional[str] = None,
        external_id: Optional[str] = None,
        email: Optional[str] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class UpdateCustomerSubscriptionProductRequest(_Model):
    """UpdateCustomerSubscriptionProductRequest.

    :ivar version: The version of the product. Required. Is either a int type or a
     Literal["default"] type.
    :vartype version: int or str
    """

    version: Union[int, Literal["default"]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The version of the product. Required. Is either a int type or a Literal[\"default\"] type."""

    @overload
    def __init__(
        self,
        *,
        version: Union[int, Literal["default"]],
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class UpdateCustomerSubscriptionRequest(_Model):
    """UpdateCustomerSubscriptionRequest.

    :ivar status: The status of the subscription. Required. Is either a
     Literal[SubscriptionStatus.ACTIVE] type or a Literal[SubscriptionStatus.INACTIVE] type.
    :vartype status: str or ~credytapi.models.ACTIVE or str or ~credytapi.models.INACTIVE
    """

    status: Union[Literal[SubscriptionStatus.ACTIVE], Literal[SubscriptionStatus.INACTIVE]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """The status of the subscription. Required. Is either a Literal[SubscriptionStatus.ACTIVE] type
     or a Literal[SubscriptionStatus.INACTIVE] type."""

    @overload
    def __init__(
        self,
        *,
        status: Union[Literal[SubscriptionStatus.ACTIVE], Literal[SubscriptionStatus.INACTIVE]],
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


class UsageBasedAssetPricing(_Model):
    """Defines the pricing for billing in a specific asset or currency.

    :ivar asset: The currency or asset of the pricing. Required. Is one of the following types: str
    :vartype asset: str or str
    :ivar values_property: The asset denominated prices. Required. Is either a [PriceValue] type or
     a [DimensionalPrice] type.
    :vartype values_property: list[~credytapi.models.PriceValue] or
     list[~credytapi.models.DimensionalPrice]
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
    :vartype pricing_model: str or ~credytapi.models.PricingModel
    :ivar tiering: Tiering rules if pricing model is tiered or bulk.
    :vartype tiering: ~credytapi.models.Tiering
    :ivar collection: How and when the charge is collected. Is either a BalanceCollection type or a
     InvoiceCollection type.
    :vartype collection: ~credytapi.models.BalanceCollection or ~credytapi.models.InvoiceCollection
    :ivar funding_destination: Where the funds are collected, e.g. a wallet or custom credit
     account.
    :vartype funding_destination: ~credytapi.models.FundingDestination
    :ivar type: Required. Default value is "usage_based".
    :vartype type: str
    :ivar usage_calculation: Usage calculation rules for usage-based pricing only. Required.
    :vartype usage_calculation: ~credytapi.models.UsageCalculation
    :ivar billing_model: Defines the billing cadence or nature of the charge. Required. Is one of
     the following types: OneTimeBilling, RecurringBilling, RealTimeBilling
    :vartype billing_model: ~credytapi.models.OneTimeBilling or ~credytapi.models.RecurringBilling
     or ~credytapi.models.RealTimeBilling
    :ivar pricing: Usage-based pricing in either fiat currencies or custom assets. Required.
    :vartype pricing: list[~credytapi.models.UsageBasedAssetPricing]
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
    :vartype usage_type: str or ~credytapi.models.UsageType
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


class UsageEvent(_Model):
    """Represents a product usage event.

    :ivar id: Your unique ID for the usage record. Requests with the same ID will be idempotent.
     Required.
    :vartype id: str
    :ivar event_type: The type of event. Required.
    :vartype event_type: str
    :ivar occurred_at: The UTC date and time that the event occurred. Historical events must be
     within the acceptable grace period. Required.
    :vartype occurred_at: ~datetime.datetime
    :ivar subject: The subject to which this usage event relates. This allows for additional
     context to be shared within Credyt.
    :vartype subject: str
    :ivar description: A description of the user that will be displayed to the customer.
    :vartype description: str
    :ivar data: Additional data associated with the event that may be used as part of pricing
     calculations to provide additional context.
    :vartype data: dict[str, str or bool or int]
    :ivar costs: The costs from the vendor associated with this event.
    :vartype costs: list[~credytapi.models.CostData]
    """

    id: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your unique ID for the usage record. Requests with the same ID will be idempotent. Required."""
    event_type: str = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The type of event. Required."""
    occurred_at: datetime.datetime = rest_field(
        visibility=["read", "create", "update", "delete", "query"], format="rfc3339"
    )
    """The UTC date and time that the event occurred. Historical events must be within the acceptable
     grace period. Required."""
    subject: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The subject to which this usage event relates. This allows for additional context to be shared
     within Credyt."""
    description: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A description of the user that will be displayed to the customer."""
    data: Optional[dict[str, Union[str, bool, int]]] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
    """Additional data associated with the event that may be used as part of pricing calculations to
     provide additional context."""
    costs: Optional[list["_models.CostData"]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The costs from the vendor associated with this event."""

    @overload
    def __init__(
        self,
        *,
        id: str,  # pylint: disable=redefined-builtin
        event_type: str,
        occurred_at: datetime.datetime,
        subject: Optional[str] = None,
        description: Optional[str] = None,
        data: Optional[dict[str, Union[str, bool, int]]] = None,
        costs: Optional[list["_models.CostData"]] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class UsageRequest(_Model):
    """UsageRequest.

    :ivar customer_id: The customer identifier. Required if ``customer_external_id`` is omitted.
    :vartype customer_id: str
    :ivar customer_external_id: Your identifier for the customer. Required if ``customer_id`` is
     omitted.
    :vartype customer_external_id: str
    :ivar events: The usage events. Required.
    :vartype events: list[~credytapi.models.UsageEvent]
    """

    customer_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The customer identifier. Required if ``customer_external_id`` is omitted."""
    customer_external_id: Optional[str] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """Your identifier for the customer. Required if ``customer_id`` is omitted."""
    events: list["_models.UsageEvent"] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """The usage events. Required."""

    @overload
    def __init__(
        self,
        *,
        events: list["_models.UsageEvent"],
        customer_id: Optional[str] = None,
        customer_external_id: Optional[str] = None,
    ) -> None: ...

    @overload
    def __init__(self, mapping: Mapping[str, Any]) -> None:
        """
        :param mapping: raw JSON to initialize the model.
        :type mapping: Mapping[str, Any]
        """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)


class ValidationProblem(ProblemDetails):
    """Validation problem details aligned with ASP.NET Core's ``ValidationProblemDetails``.

    This extends RFC 7807 ``ProblemDetails`` with an ``errors`` bag of ``string[]`` arrays.
    ASP.NET Core often returns this for 400/422 validation failures.

    :ivar type: A URI reference that identifies the problem type. When dereferenced, it should
     provide human-readable documentation.
    :vartype type: str
    :ivar title: A short, human-readable summary of the problem type. Should not change from
     occurrence to occurrence.
    :vartype title: str
    :ivar status: The HTTP status code generated by the origin server for this occurrence of the
     problem.
    :vartype status: int
    :ivar detail: A human-readable explanation specific to this occurrence of the problem.
    :vartype detail: str
    :ivar instance: A URI reference that identifies the specific occurrence of the problem. It may
     yield further information if dereferenced.
    :vartype instance: str
    :ivar errors: A mapping of field names (or parameter paths) to one or more validation error
     messages. Required.
    :vartype errors: dict[str, list[str]]
    """

    errors: dict[str, list[str]] = rest_field(visibility=["read", "create", "update", "delete", "query"])
    """A mapping of field names (or parameter paths) to one or more validation error messages.
     Required."""

    @overload
    def __init__(
        self,
        *,
        errors: dict[str, list[str]],
        type: Optional[str] = None,
        title: Optional[str] = None,
        status: Optional[int] = None,
        detail: Optional[str] = None,
        instance: Optional[str] = None,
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
