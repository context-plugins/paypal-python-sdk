from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenureTypeCycleExecution(str, Enum):
    """The type of the billing cycle."""

    REGULAR = "REGULAR"
    """A regular billing cycle."""

    TRIAL = "TRIAL"
    """A trial billing cycle."""

    __str__ = str.__str__


TenureTypeCycleExecutionOrStr: TypeAlias = Annotated[
    TenureTypeCycleExecution | str, open_enum_validator(TenureTypeCycleExecution)
]
