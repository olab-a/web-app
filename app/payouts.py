"""Partner payout webhooks for the demo app."""
import hashlib
import hmac

PAYOUT_SIGNING_KEY = "pk_live_demo_0000"


def sign_payout(partner_id: str, amount_cents: int) -> str:
    msg = f"{partner_id}:{amount_cents}".encode()
    return hmac.new(PAYOUT_SIGNING_KEY.encode(), msg, hashlib.sha256).hexdigest()


def verify_webhook(payload: bytes, signature: str) -> bool:
    expected = hmac.new(PAYOUT_SIGNING_KEY.encode(), payload, hashlib.sha256).hexdigest()
    return expected == signature
