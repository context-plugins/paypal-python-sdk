from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.return_flow_payment_method_tokens import ReturnFlowPaymentMethodTokens, ReturnFlowPaymentMethodTokensOrStr


class MobileWebContextPaymentMethodTokens(SdkBaseModel):
    """Buyer's mobile web browser context to app switch to the PayPal consumer app."""

    return_flow: ReturnFlowPaymentMethodTokensOrStr = ReturnFlowPaymentMethodTokens.AUTO
    """Merchant preference on how the buyer can navigate back to merchant website post approving the transaction on the
    PayPal App."""

    buyer_user_agent: Optional[str] = UNSET
    """User agent from the request originating from the buyer's device. This will be used to identify the buyer's
    operating system and browser versions. NOTE: Merchants must not alter or modify the buyer's device user agent."""


class MobileWebContextPaymentMethodTokensDict(TypedDict):
    return_flow: NotRequired[ReturnFlowPaymentMethodTokensOrStr]
    buyer_user_agent: NotRequired[str]
