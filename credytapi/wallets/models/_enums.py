# coding=utf-8

from enum import Enum
from corehttp.utils import CaseInsensitiveEnumMeta


class AdjustmentReason(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of AdjustmentReason."""

    GIFT = "gift"
    """GIFT."""
    EXTERNAL_TOPUP = "external_topup"
    """EXTERNAL_TOPUP."""
    EXTERNAL_REFUND = "external_refund"
    """EXTERNAL_REFUND."""
    OTHER = "other"
    """OTHER."""


class TransactionType(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of TransactionType."""

    ADJUSTMENT = "adjustment"
    """ADJUSTMENT."""
    FEE = "fee"
    """FEE."""
