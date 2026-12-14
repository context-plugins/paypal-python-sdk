from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LinkHttpMethodTransactionSearch(str, Enum):
    """The HTTP method required to make the related call."""

    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"
    HEAD = "HEAD"
    CONNECT = "CONNECT"
    OPTIONS = "OPTIONS"
    PATCH = "PATCH"

    __str__ = str.__str__


LinkHttpMethodTransactionSearchOrStr: TypeAlias = Annotated[
    LinkHttpMethodTransactionSearch | str, open_enum_validator(LinkHttpMethodTransactionSearch)
]
