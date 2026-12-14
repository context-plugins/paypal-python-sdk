from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.subscription_card_verification_method import (
    SubscriptionCardVerificationMethod,
    SubscriptionCardVerificationMethodOrStr,
)


class CardVerificationSubscriptions(SdkBaseModel):
    """The API caller can opt in to verify the card through PayPal offered verification services (e.g. Smart Dollar
    Auth, 3DS)."""

    method: SubscriptionCardVerificationMethodOrStr = SubscriptionCardVerificationMethod.SCA_WHEN_REQUIRED
    """The method used for card verification."""


class CardVerificationSubscriptionsDict(TypedDict):
    method: NotRequired[SubscriptionCardVerificationMethodOrStr]
