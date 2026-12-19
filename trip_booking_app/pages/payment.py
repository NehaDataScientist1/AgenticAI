import streamlit as st

from utils.state import set_page, ensure_state
from utils.payment import make_upi_qr_image, simulate_upi_payment, show_payment_success_animation
from utils.booking import create_booking_from_state
from utils.ticket_pdf import TicketMeta, download_ticket_button, render_ticket_pdf_bytes


def render() -> None:
    ensure_state()
    st.subheader("Dummy UPI Payment")

    pb = st.session_state.pricing
    if not pb:
        st.warning("Pricing not found. Go to Pricing first.")
        set_page("pricing")
        st.stop()

    route = st.session_state.route
    sel = st.session_state.selection
    upi_id = st.session_state.payment.get("upi_id", "travelbooking@upi")
    amount = int(pb.total)

    st.session_state.payment["amount"] = amount

    # passenger names (demo)
    passenger_names = st.session_state.get("passengers") or []
    if not passenger_names:
        # default passenger names
        passenger_names = [f"Passenger {i+1}" for i in range(int(route.get("adults", 2) or 2))]
        st.session_state.passengers = passenger_names

    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("""<div class='box' style='padding:16px;'>
          <div style='font-weight:900;font-size:16px;'>Pay via UPI</div>
          <div style='color:var(--muted);margin-top:6px;'>UPI ID</div>
          <div style='font-weight:900;margin-top:8px;'>%s</div>
          <div style='margin-top:10px;color:var(--muted);'>Amount: <b>₹%s</b></div>
          <div style='margin-top:8px;color:var(--muted);font-size:12px;'>Transaction is simulated (demo only).</div>
        </div>""" % (upi_id, f"{amount:,}"), unsafe_allow_html=True)

        if st.button("Pay Now", use_container_width=True, type="primary"):
            with st.spinner("Generating UPI transaction and confirming..."):
                # Simulate QR scan delay
                result = simulate_upi_payment(amount=amount, upi_id=upi_id)

            if result.status == "success":
                st.session_state.payment["status"] = "success"
                st.session_state.payment["tx_id"] = result.tx_id
                show_payment_success_animation()
                st.session_state.booking = None

                # create booking record on payment success
                booking = create_booking_from_state(
                    passenger_names=passenger_names,
                    amount=amount,
                )

                st.session_state.booking = {
                    "booking_id": booking.booking_id,
                    "status": booking.status,
                    "created_at": booking.created_at,
                    "passenger_names": passenger_names,
                    "amount": amount,
                }

                set_page("confirmation")
                st.rerun()
            else:
                st.session_state.payment["status"] = "failed"
                st.error("Payment failed (demo).")

    with col2:
        qr_bytes = make_upi_qr_image(upi_id=upi_id, name="TravelBooking", amount=amount)
        st.markdown("<div class='box' style='padding:16px;display:flex;flex-direction:column;align-items:center;gap:10px;'>" , unsafe_allow_html=True)
        st.image(qr_bytes, width=220)
        st.caption("Scan QR to pay (demo)")
        st.markdown("</div>", unsafe_allow_html=True)

    st.divider()
    st.subheader("Passenger details (demo)")
    adults = int(route.get("adults", 2) or 2)
    names = []
    for i in range(adults):
        nm = st.text_input(f"Passenger {i+1} name", value=passenger_names[i] if i < len(passenger_names) else "", key=f"pname_{i}")
        names.append(nm)
    if st.button("Save Passenger Names"):
        st.session_state.passengers = names
        st.success("Saved.")

