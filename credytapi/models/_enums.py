# coding=utf-8

from enum import Enum
from corehttp.utils import CaseInsensitiveEnumMeta


class CustomerSubscriptionStatus(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of CustomerSubscriptionStatus."""

    ACTIVE = "active"
    """ACTIVE."""
    INACTIVE = "inactive"
    """INACTIVE."""


class RedirectionType(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of RedirectionType."""

    RETURN_URL = "return_url"
    """RETURN_URL."""
    PORTAL = "portal"
    """PORTAL."""


class RequiredActionType(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of RequiredActionType."""

    PAYMENT = "payment"
    """PAYMENT."""
    PAYMENT_METHOD = "payment_method"
    """PAYMENT_METHOD."""


class SubscriptionStatus(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of SubscriptionStatus."""

    ACTIVE = "active"
    """ACTIVE."""
    INACTIVE = "inactive"
    """INACTIVE."""
    SCHEDULED = "scheduled"
    """SCHEDULED."""
    ACTION_REQUIRED = "action_required"
    """ACTION_REQUIRED."""


class TopUpStatus(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of TopUpStatus."""

    INITIATED = "initiated"
    """INITIATED."""
    PENDING = "pending"
    """PENDING."""
    SUCCEEDED = "succeeded"
    """SUCCEEDED."""
    FAILED = "failed"
    """FAILED."""
    EXPIRED = "expired"
    """EXPIRED."""
