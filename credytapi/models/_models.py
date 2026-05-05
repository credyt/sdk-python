# pylint: disable=too-many-lines
# coding=utf-8
# pylint: disable=useless-super-delegation

import datetime
import decimal
from typing import Any, Literal, Mapping, Optional, TYPE_CHECKING, Union, overload

from .._utils.model_base import Model as _Model, rest_field
from ._enums import SubscriptionStatus

if TYPE_CHECKING:
    from .. import models as _models
    from ..productcatalog import models as _productcatalog_models2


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
    usage_type: Union[str, "_productcatalog_models2.UsageType"] = rest_field(
        visibility=["read", "create", "update", "delete", "query"]
    )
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
        usage_type: Union[str, "_productcatalog_models2.UsageType"],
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
