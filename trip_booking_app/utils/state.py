import streamlit as st


def ensure_state() -> None:
    """Initialize all keys used across pages."""

    defaults = {
        "theme": "light",  # light | dark
        "page": "home",  # home | packages | homestays | food | places | pricing | payment | confirmation | ticket
        "route": {
            "from_city": "Hyderabad (HYD)",
            "to_city": "Goa",
            "checkin": None,
            "checkout": None,
            "adults": 2,
        },
        "selection": {
            "package_id": None,  # homestay option id
            "activity_ids": [],
            "food_plan_id": None,
        },
        "pricing": None,
        "passengers": [],  # list of dicts: {name, type}
        "booking": None,  # dict with booking_id, status, etc.
        "payment": {
            "status": None,  # pending|success|failed
            "tx_id": None,
            "upi_id": "travelbooking@upi",
            "amount": 0,
        },
        "reviews": [],
    }

    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def set_page(page: str) -> None:
    st.session_state.page = page

