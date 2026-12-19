"""PhonePe-style payment demo helper.

Real payments require backend order creation + verification.
This module provides a clean UI placeholder flow for Streamlit.
"""

from dataclasses import dataclass


@dataclass
class PaymentResult:
    status: str  # 'success' | 'failed'
    tx_id: str


def simulate_phonepe_payment(amount_rupees: int) -> PaymentResult:
    # Demo only: always succeeds.
    tx_id = f"PP_DEMO_{amount_rupees}"
    return PaymentResult(status="success", tx_id=tx_id)

