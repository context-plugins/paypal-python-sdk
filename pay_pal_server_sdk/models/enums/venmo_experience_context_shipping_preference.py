from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VenmoExperienceContextShippingPreference(str, Enum):
    """The shipping preference. This only applies to PayPal payment source."""

    GET_FROM_FILE = "GET_FROM_FILE"
    """Use the payer-provided shipping address on the PayPal site."""

    NO_SHIPPING = "NO_SHIPPING"
    """Redact the shipping address from the PayPal site. Recommended for digital goods."""

    SET_PROVIDED_ADDRESS = "SET_PROVIDED_ADDRESS"
    """Use the merchant/platform-provided address. The payer cannot change this address on the PayPal site. If the
    merchant does not pass an address, the customer can choose the address on the PayPal site."""

    __str__ = str.__str__


VenmoExperienceContextShippingPreferenceOrStr: TypeAlias = Annotated[
    VenmoExperienceContextShippingPreference | str, open_enum_validator(VenmoExperienceContextShippingPreference)
]
