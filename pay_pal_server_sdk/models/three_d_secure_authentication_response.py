from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enrollment_status import EnrollmentStatusOrStr
from .enums.pa_res_status import PaResStatusOrStr


class ThreeDSecureAuthenticationResponse(SdkBaseModel):
    """Results of 3D Secure Authentication."""

    authentication_status: Optional[PaResStatusOrStr] = UNSET
    """Transactions status result identifier. The outcome of the issuer's authentication."""

    enrollment_status: Optional[EnrollmentStatusOrStr] = UNSET
    """Status of Authentication eligibility."""


class ThreeDSecureAuthenticationResponseDict(TypedDict):
    authentication_status: NotRequired[PaResStatusOrStr]
    enrollment_status: NotRequired[EnrollmentStatusOrStr]
