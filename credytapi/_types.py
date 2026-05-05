# coding=utf-8

from typing import TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .productcatalog import models as _productcatalog_models1
CollectionMethodVariant = Union[
    "_productcatalog_models1.BalanceCollection", "_productcatalog_models1.InvoiceCollection"
]
UsageBasedBillingModelVariant = Union[
    "_productcatalog_models1.OneTimeBilling",
    "_productcatalog_models1.RecurringBilling",
    "_productcatalog_models1.RealTimeBilling",
]
FixedBillingModelVariant = Union["_productcatalog_models1.OneTimeBilling", "_productcatalog_models1.RecurringBilling"]
PriceVariant = Union["_productcatalog_models1.UsageBasedPrice", "_productcatalog_models1.FixedPrice"]
