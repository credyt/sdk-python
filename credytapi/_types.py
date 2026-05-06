# coding=utf-8

from typing import TYPE_CHECKING, Union

if TYPE_CHECKING:
    from . import models as _models
CollectionMethodVariant = Union["_models.BalanceCollection", "_models.InvoiceCollection"]
UsageBasedBillingModelVariant = Union["_models.OneTimeBilling", "_models.RecurringBilling", "_models.RealTimeBilling"]
FixedBillingModelVariant = Union["_models.OneTimeBilling", "_models.RecurringBilling"]
PriceVariant = Union["_models.UsageBasedPrice", "_models.FixedPrice"]
