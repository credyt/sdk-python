# coding=utf-8
# pylint: disable=wrong-import-position

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ._patch import *  # pylint: disable=unused-wildcard-import

from ._operations import WalletsOperations  # type: ignore
from ._operations import BillingPortalOperations  # type: ignore
from ._operations import VendorsOperations  # type: ignore
from ._operations import WebhooksOperations  # type: ignore
from ._operations import AssetsOperations  # type: ignore
from ._operations import ProductsOperations  # type: ignore
from ._operations import CustomersOperations  # type: ignore
from ._operations import TopUpsOperations  # type: ignore
from ._operations import EventsOperations  # type: ignore
from ._operations import AccountsOperations  # type: ignore

from ._patch import __all__ as _patch_all
from ._patch import *
from ._patch import patch_sdk as _patch_sdk

__all__ = [
    "WalletsOperations",
    "BillingPortalOperations",
    "VendorsOperations",
    "WebhooksOperations",
    "AssetsOperations",
    "ProductsOperations",
    "CustomersOperations",
    "TopUpsOperations",
    "EventsOperations",
    "AccountsOperations",
]
__all__.extend([p for p in _patch_all if p not in __all__])  # pyright: ignore
_patch_sdk()
