# coding=utf-8

from enum import Enum
from corehttp.utils import CaseInsensitiveEnumMeta


class WebhookEventStatus(str, Enum, metaclass=CaseInsensitiveEnumMeta):
    """Webhook event status."""

    SUCCESS = "Success"
    """Event was successfully delivered."""
    FAILED = "Failed"
    """Event delivery failed."""
