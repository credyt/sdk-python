# coding=utf-8

from enum import Enum
from corehttp.utils import CaseInsensitiveEnumMeta


class CostBasis(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of CostBasis."""

    AUTO = "auto"
    """AUTO."""


class EntitlementPurpose(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of EntitlementPurpose."""

    BUNDLED = "bundled"
    """BUNDLED."""
    PROMOTION = "promotion"
    """PROMOTION."""


class EntitlementRefreshStrategy(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of EntitlementRefreshStrategy."""

    EXPIRE_AND_REPLACE = "expire_and_replace"
    """EXPIRE_AND_REPLACE."""
    ROLLOVER = "rollover"
    """ROLLOVER."""


class Interval(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of Interval."""

    DAY = "day"
    """DAY."""
    WEEK = "week"
    """WEEK."""
    MONTH = "month"
    """MONTH."""
    YEAR = "year"
    """YEAR."""


class PricingModel(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Defines the model used for pricing."""

    FLAT = "flat"
    """FLAT."""
    TIERED = "tiered"
    """TIERED."""
    BULK = "bulk"
    """BULK."""
    PACKAGE = "package"
    """PACKAGE."""


class ProductVersionStatus(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Represents the status of a specific product version."""

    DRAFT = "draft"
    """Draft product versions can be modified but not subscribed to."""
    PUBLISHED = "published"
    """Published product versions can be subscribed to but not modified."""
    ARCHIVED = "archived"
    """Archived product versions can not be modified or subscribed to."""


class TierBasis(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of TierBasis."""

    UNIT = "unit"
    """UNIT."""
    VOLUME = "volume"
    """VOLUME."""
    PACKAGE = "package"
    """PACKAGE."""
    CUSTOM = "custom"
    """CUSTOM."""


class TierCadence(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of TierCadence."""

    LIFETIME = "lifetime"
    """LIFETIME."""
    MONTHLY = "monthly"
    """MONTHLY."""
    QUARTERLY = "quarterly"
    """QUARTERLY."""
    YEARLY = "yearly"
    """YEARLY."""
    CUSTOM = "custom"
    """CUSTOM."""


class UsageType(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Type of UsageType."""

    UNIT = "unit"
    """UNIT."""
    VOLUME = "volume"
    """VOLUME."""
    UNIT_AND_VOLUME = "unit_and_volume"
    """UNIT_AND_VOLUME."""
    CUSTOM = "custom"
    """CUSTOM."""
