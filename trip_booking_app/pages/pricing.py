import streamlit as st


from utils.state import ensure_state, set_page
from utils.pricing import compute_pricing


def render() -> None:
    ensure_state()
    st.subheader("Pricing Breakdown")

    route = st.session_state.route
    sel = st.session_state.selection

    if not sel.get("package_id"):
        st.warning("Select a homestay first.")
        set_page("homestays")
        st.stop()

    if not sel.get("food_plan_id"):
        st.warning("Select a food plan first.")
        set_page("food")
        st.stop()

    if not sel.get("activity_ids"):
        st.info("Select at least one experience.")

    pb = compute_pricing(
        package_id=sel["package_id"],
        activity_ids=sel.get("activity_ids", []),
        food_plan_id=sel["food_plan_id"],
        adults=int(route.get("adults", 2) or 2),
        nights=2,
        travel_days=2,
    )

    st.session_state.pricing = pb

    cols = st.columns(2)
    with cols[0]:
        st.metric("Flights", f"₹{pb.flights_cost:,}")
        st.metric("Hotel", f"₹{pb.hotel_cost:,}")
        st.metric("Food", f"₹{pb.food_cost:,}")
    with cols[1]:
        st.metric("Local Travel", f"₹{pb.local_travel_cost:,}")
        st.metric("Taxes", f"₹{pb.taxes:,}")
        st.metric("TOTAL", f"₹{pb.total:,}")

    st.divider()
    st.subheader("Ready to pay?")
    if st.button("Continue to Payment →", use_container_width=True, type="primary"):
        set_page("payment")

