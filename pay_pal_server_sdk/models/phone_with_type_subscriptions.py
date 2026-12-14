from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.phone_type_subscriptions import PhoneTypeSubscriptionsOrStr
from .phone_number_subscriptions import PhoneNumberSubscriptions, PhoneNumberSubscriptionsDict


class PhoneWithTypeSubscriptions(SdkBaseModel):
    """The phone information."""

    phone_type: Optional[PhoneTypeSubscriptionsOrStr] = UNSET
    """The phone type."""

    phone_number: PhoneNumberSubscriptions
    """The phone number, in its canonical international `E.164 numbering plan format
    <https://www.itu.int/rec/T-REC-E.164/en>`__."""


class PhoneWithTypeSubscriptionsDict(TypedDict):
    phone_type: NotRequired[PhoneTypeSubscriptionsOrStr]
    phone_number: PhoneNumberSubscriptionsDict
