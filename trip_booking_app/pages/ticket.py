import streamlit as st
from datetime import date

from utils.state import set_page, ensure_state
from data.goa_data import HOMESTAYS
from utils.ticket_pdf import TicketMeta, render_ticket_pdf_bytes, download_ticket_button


def render() -> None:
    ensure_state()
    st.subheader("E-Ticket Generation")

    booking = st.session_state.get("booking")
    pb = st.session_state.get("pricing")

    if not booking:
        st.warning("No booking found. Please complete payment.")
        set_page("payment")
        st.stop()

    route = st.session_state.route
    sel = st.session_state.selection

    checkin = route.get("checkin") or date.today()
    checkout = route.get("checkout") or (checkin.replace(day=min(checkin.day + 2, 28)))

    homestay_name = "—"
    if sel.get("package_id"):
        homestay_name = next((h.name for h in HOMESTAYS if h.id == sel["package_id"]), "—")

    activity_names = []
    activity_map = {
        "beaches": "North Goa Beaches (2 beaches)",
        "old_goa": "Old Goa Churches & Heritage Walk",
        "dudhsagar": "Dudhsagar Waterfall (day tour)",
        "spice_farm": "Spice Farm & Local Culture",
    }
    for a_id in (sel.get("activity_ids") or []):
        activity_names.append(activity_map.get(a_id, a_id))

    food_name_map = {
        "hygiene_basic": "Hygiene Basic (Veg-focused)",
        "hygiene_balanced": "Hygiene Balanced (Veg/Non-veg)",
        "hygiene_premium": "Hygiene Premium (Curated dining)",
    }
    food_plan_name = food_name_map.get(sel.get("food_plan_id"), str(sel.get("food_plan_id")))


    payment = st.session_state.get("payment", {})
    meta = TicketMeta(
        booking_id=booking["booking_id"],
        payment_tx_id=payment.get("tx_id") or "—",
        upi_id=payment.get("upi_id") or "travelbooking@upi",
        amount=int(booking.get("amount") or pb.total if pb else 0),
    )

    ticket_bytes = render_ticket_pdf_bytes(
        passenger_names=booking.get("passenger_names") or [],
        from_city=route.get("from_city"),
        to_city=route.get("to_city"),
        checkin=checkin,
        checkout=checkout,
        homestay_name=homestay_name,
        activity_names=activity_names,
        food_plan_name=food_plan_name,
        meta=meta,
    )

    st.markdown(
        "<div class='box' style='padding:14px;'>"
        "<b>Booking Reference:</b> %s<br/>"
        "<b>Payment ID:</b> %s<br/>"
        "<b>Total:</b> ₹%s"
        "</div>"
        % (meta.booking_id, meta.payment_tx_id, f"{meta.amount:,}"),
        unsafe_allow_html=True,
    )


    download_ticket_button(ticket_pdf_bytes=ticket_bytes, file_name=f"e-ticket_{meta.booking_id}.pdf")

    st.divider()
    if st.button("Start New Booking", use_container_width=True, type="primary"):
        # reset minimal keys
        st.session_state.selection = {"package_id": None, "activity_ids": [], "food_plan_id": None}
        st.session_state.pricing = None
        st.session_state.booking = None
        st.session_state.payment = {
            "status": None,
            "tx_id": None,
            "upi_id": "travelbooking@upi",
            "amount": 0,
        }
        set_page("home")
        st.rerun()

