import streamlit as st
from datetime import date, timedelta

from utils.state import set_page


def render() -> None:
    st.markdown("""
    <div style='padding:22px;border-radius:18px;background:linear-gradient(90deg, rgba(37,99,235,0.18), rgba(124,58,237,0.18)); border:1px solid rgba(255,255,255,0.18);'>
      <div style='font-size:34px;font-weight:900;line-height:1.1;'>Hyd → Goa</div>
      <div style='color:var(--muted);margin-top:8px;font-size:15px;'>Book safe stays, hygienic food, and curated places — demo flow with UPI QR + e-ticket.</div>
    </div>
    """, unsafe_allow_html=True)

    with st.container():
        c1, c2, c3 = st.columns([1.1, 1.1, 0.9])
        with c1:
            from_city = st.text_input("From", value="Hyderabad (HYD)", disabled=True)
        with c2:
            to_city = st.text_input("To", value="Goa")
        with c3:
            adults = st.number_input("Travelers (Adults)", min_value=1, max_value=6, value=2, step=1)

        c4, c5 = st.columns(2)
        with c4:
            checkin = st.date_input("Departure (Check-in)", value=date.today())
        with c5:
            checkout = st.date_input(
                "Return (Check-out)",
                value=checkin + timedelta(days=2),
                disabled=True,
                help="Demo uses fixed 2 Days & 2 Nights.",
            )

        # Budget selector (UI only)
        budget = st.select_slider(
            "Budget (demo filter)",
            options=["Value", "Comfort", "Premium"],
            value="Comfort",
        )

        st.caption("Note: This demo is fixed for 2 Days & 2 Nights, and pricing uses sample amounts.")

    # Booking widget
    st.divider()
    colA, colB = st.columns([1, 0.9])
    with colA:
        st.subheader("Trip summary")
        st.markdown(
            f"""<div class='box' style='padding:14px;'>
            <div><b>From:</b> {st.session_state.route.get('from_city')}</div>
            <div><b>To:</b> {to_city}</div>
            <div><b>Dates:</b> {checkin.strftime('%d %b %Y')} → {(checkin + timedelta(days=2)).strftime('%d %b %Y')}</div>
            <div><b>Adults:</b> {adults}</div>
            <div><b>Budget:</b> {budget}</div>
            </div>""",
            unsafe_allow_html=True,
        )

    with colB:
        st.subheader("Get recommendations")
        if st.button("Search Goa Packages", type="primary", use_container_width=True):
            st.session_state.route["to_city"] = to_city
            st.session_state.route["checkin"] = checkin
            st.session_state.route["checkout"] = checkin + timedelta(days=2)
            st.session_state.route["adults"] = adults
            st.session_state.selection["activity_ids"] = ["beaches", "old_goa"]
            st.session_state.selection["package_id"] = "hs_panaji_altinho"
            st.session_state.selection["food_plan_id"] = "hygiene_balanced"
            set_page("packages")

