from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenureTypeSubscriptions(str, Enum):
    """The tenure type of the billing cycle. In case of a plan having trial cycle, only 2 trial cycles are allowed per
    plan."""

    REGULAR = "REGULAR"
    """A regular billing cycle."""

    TRIAL = "TRIAL"
    """A trial billing cycle."""

    __str__ = str.__str__


TenureTypeSubscriptionsOrStr: TypeAlias = Annotated[
    TenureTypeSubscriptions | str, open_enum_validator(TenureTypeSubscriptions)
]
