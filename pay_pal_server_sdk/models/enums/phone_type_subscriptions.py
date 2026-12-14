from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PhoneTypeSubscriptions(str, Enum):
    """The phone type."""

    FAX = "FAX"
    HOME = "HOME"
    MOBILE = "MOBILE"
    OTHER = "OTHER"
    PAGER = "PAGER"

    __str__ = str.__str__


PhoneTypeSubscriptionsOrStr: TypeAlias = Annotated[
    PhoneTypeSubscriptions | str, open_enum_validator(PhoneTypeSubscriptions)
]
