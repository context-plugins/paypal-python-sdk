from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.authentication_eligibility_status import AuthenticationEligibilityStatusOrStr
from .enums.pa_res_status import PaResStatusOrStr


class ThreeDSecureAuthenticationResponsePaymentMethodTokens(SdkBaseModel):
    """Results of 3D Secure Authentication."""

    authentication_status: Optional[PaResStatusOrStr] = UNSET
    """Transactions status result identifier. The outcome of the issuer's authentication."""

    enrollment_status: Optional[AuthenticationEligibilityStatusOrStr] = UNSET
    """Status of Authentication eligibility."""


class ThreeDSecureAuthenticationResponsePaymentMethodTokensDict(TypedDict):
    authentication_status: NotRequired[PaResStatusOrStr]
    enrollment_status: NotRequired[AuthenticationEligibilityStatusOrStr]
