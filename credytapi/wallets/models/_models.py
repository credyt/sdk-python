# coding=utf-8
# pylint: disable=useless-super-delegation

import datetime
import decimal
from typing import Any, Mapping, Optional, TYPE_CHECKING, Union, overload

from ..._utils.model_base import Model as _Model, rest_field

if TYPE_CHECKING:
    from .. import models as _models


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
    :vartype reason: str or ~credytapi.wallets.models.AdjustmentReason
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


class GetTransactionResponse(_Model):
    """GetTransactionResponse.

    :ivar id: The unique ID of the adjustment transaction. Required.
    :vartype id: str
    :ivar type: The type of transaction. Required. Known values are: "adjustment" and "fee".
    :vartype type: str or ~credytapi.wallets.models.TransactionType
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
    :vartype accounts: list[~credytapi.wallets.models.WalletAccountSummary]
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
