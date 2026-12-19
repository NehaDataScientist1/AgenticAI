import random
from dataclasses import dataclass
from datetime import datetime

import streamlit as st


@dataclass
class BookingRecord:
    booking_id: str
    status: str
    created_at: str


def generate_booking_id(prefix: str = "MBT") -> str:
    now = datetime.now()
    return f"{prefix}-{now.strftime('%Y%m%d')}-{random.randint(1000, 9999)}"


def create_booking_from_state(*, passenger_names: list[str], amount: int) -> BookingRecord:
    booking_id = generate_booking_id()
    now = datetime.now().isoformat(timespec="seconds")

    st.session_state.booking = {
        "booking_id": booking_id,
        "status": "confirmed",
        "created_at": now,
        "passenger_names": passenger_names,
        "amount": amount,
    }

    return BookingRecord(booking_id=booking_id, status="confirmed", created_at=now)

