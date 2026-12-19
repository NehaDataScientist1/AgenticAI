import streamlit as st

from utils.state import set_page, ensure_state
from utils.booking import generate_booking_id


def render() -> None:
    ensure_state()
    st.subheader("Booking Confirmation")

    booking = st.session_state.get("booking")
    pb = st.session_state.get("pricing")

    if not booking:
        st.warning("No booking found. Go to Payment first.")
        set_page("payment")
        st.stop()

    st.success("Payment confirmed ✅")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            """<div class='box' style='padding:14px;'>
            <div style='font-weight:900;font-size:16px;'>Booking ID</div>
            <div style='margin-top:6px;font-weight:900;color:var(--brand1);font-size:20px;'><span>%s</span></div>
            </div>"""
            % booking["booking_id"],
            unsafe_allow_html=True,
        )
        st.markdown(
            """<div class='box' style='padding:14px;margin-top:12px;'>
            <div style='font-weight:900;'>Trip</div>
            <div style='color:var(--muted);margin-top:6px;'>%s → %s</div>
            <div style='color:var(--muted);margin-top:6px;'>%s</div>
            </div>"""
            % (
                st.session_state.route.get("from_city"),
                st.session_state.route.get("to_city"),
                f"2 Days & 2 Nights (demo)",
            ),
            unsafe_allow_html=True,
        )

    with c2:
        st.markdown(
            """<div class='box cardHover' style='padding:14px;'>
            <div style='font-weight:900;'>Amount</div>
            <div style='font-weight:900;font-size:22px;color:var(--good);margin-top:6px;'>{amount}</div>
            <div style='color:var(--muted);margin-top:6px;'>Includes taxes (demo pricing)</div>
            </div>""".format(amount=f"₹{int(booking['amount']):,}"),
            unsafe_allow_html=True,
        )

        st.markdown(
            """<div class='box' style='padding:14px;margin-top:12px;'>
            <div style='font-weight:900;'>Passengers</div>
            <div style='color:var(--muted);margin-top:8px;'>%s</div>
            </div>"""
            % "<br/>".join([n for n in booking.get("passenger_names", [])]),
            unsafe_allow_html=True,
        )

    if st.button("Continue to E-Ticket →", use_container_width=True, type="primary"):
        set_page("ticket")
        st.rerun()

