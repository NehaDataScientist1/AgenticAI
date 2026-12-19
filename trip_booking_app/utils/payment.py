from dataclasses import dataclass
import random
import io

import qrcode
import streamlit as st


@dataclass
class PaymentResult:
    status: str  # success | failed
    tx_id: str


def make_upi_qr_image(upi_id: str, name: str, amount: int) -> bytes:
    """Return PNG bytes for a demo UPI QR.

    Note: For demo purposes only; QR content uses a simplified UPI scheme.
    """
    # Simplified UPI QR payload
    payload = f"upi://pay?pa={upi_id}&pn={name}&am={amount}&cu=INR"

    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=8,
        border=2,
    )
    qr.add_data(payload)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def simulate_upi_payment(*, amount: int, upi_id: str) -> PaymentResult:
    # Demo: always succeeds.
    # Generate a realistic-looking transaction id.
    tx_id = f"TXN{random.randint(100000, 999999)}"
    return PaymentResult(status="success", tx_id=tx_id)


def show_payment_success_animation() -> None:
    st.balloons()
    st.success("Payment successful! 🎉")

