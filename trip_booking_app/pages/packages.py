import streamlit as st

from utils.state import set_page
from data.goa_data import HOMESTAYS, TouristPlace


def render() -> None:
    st.subheader("Goa Travel Package Highlights")

    # Tabs: Flights / Hotels / Food / Places
    t1, t2, t3, t4 = st.tabs(["Flights", "Hotels", "Food", "Places"])

    with t1:
        st.markdown("""<div class='box cardHover' style='padding:16px;'>
            <b>Flight (Demo)</b>
            <div style='color:var(--muted);margin-top:8px;'>Hyderabad → Goa (INR 12,000 estimate)</div>
            <div style='margin-top:10px;'>
              <span class='brandGradient' style='font-weight:800;'>Non-stop comfort</span>
              <div style='color:var(--muted);font-size:13px;'>Seats vary by demo selection. Payment is simulated.</div>
            </div>
        </div>""", unsafe_allow_html=True)

    with t2:
        st.write("Pick a safe, hygienic stay (couple friendly + family safe).")
        col1, col2 = st.columns(2)
        chosen_id = st.session_state.selection.get("package_id")
        if not chosen_id:
            chosen_id = HOMESTAYS[0].id
            st.session_state.selection["package_id"] = chosen_id

        # Show 3 items max for compactness
        for hs in HOMESTAYS:
            with col1 if hs.id.endswith("1") else col2:
                st.markdown("""<div class='box cardHover' style='padding:14px;margin-bottom:12px;'>
                  <div style='font-weight:800;'>{name}</div>
                  <div style='color:var(--muted);font-size:13px;margin-top:4px;'>Rating {rating}/5 • ₹{price}/night</div>
                  <div style='margin-top:10px;color:var(--muted);font-size:13px;'>{desc}</div>
                </div>""".format(name=hs.name, rating=hs.rating, price=hs.price_per_night, desc=hs.description), unsafe_allow_html=True)

        st.button("Choose Homestays →", on_click=lambda: set_page("homestays"), use_container_width=True, type="primary")

    with t3:
        st.markdown("""<div class='box' style='padding:16px;'>
          <b>Food Plan (Demo)</b>
          <div style='color:var(--muted);margin-top:8px;'>Hygiene-first dining recommendations with ratings and cleanliness badges.</div>
        </div>""", unsafe_allow_html=True)
        st.button("View Food Recommendations →", on_click=lambda: set_page("food"), use_container_width=True)

    with t4:
        st.markdown("""<div class='box' style='padding:16px;'>
          <b>Curated Places (Goa)</b>
          <div style='color:var(--muted);margin-top:8px;'>Beaches, heritage, and scenic day trips.</div>
        </div>""", unsafe_allow_html=True)
        st.button("Browse Places →", on_click=lambda: set_page("places"), use_container_width=True)

    st.divider()

    # Suggested next step
    st.info("Next: select your safe homestay, then confirm payment.")

    st.button("Continue to Pricing →", on_click=lambda: set_page("pricing"), use_container_width=True, type="primary")

