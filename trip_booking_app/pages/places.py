import streamlit as st

from data.goa_data import TOURIST_PLACES
from utils.state import set_page


def render() -> None:
    st.subheader("Tourist Places in Goa")

    cols = st.columns(3)
    for i, tp in enumerate(TOURIST_PLACES):
        with cols[i % 3]:
            st.markdown(
                """<div class='box cardHover' style='padding:14px;'>
                  <div style='font-weight:900;'>%s</div>
                  <div style='color:var(--muted);margin-top:6px;font-size:13px;'>Best time: %s</div>
                  <div style='color:var(--muted);font-size:13px;margin-top:10px;'>%s</div>
                  <div style='margin-top:10px;color:var(--brand2);font-weight:900;font-size:12px;'>Image: %s</div>
                </div>"""
                % (tp.name, tp.best_time, tp.description, tp.image_label),
                unsafe_allow_html=True,
            )

    st.divider()
    st.subheader("Pick experiences for your itinerary (demo)")

    activity_map = {
        "beaches": "North Goa Beaches (Baga/Calangute)",
        "old_goa": "Old Goa Churches & Heritage Walk",
        "dudhsagar": "Dudhsagar Waterfall (day tour)",
        "spice_farm": "Spice Farm & Local Culture",
    }

    selected = st.multiselect(
        "Choose 1–3 experiences",
        options=list(activity_map.keys()),
        default=["beaches", "old_goa"],
        format_func=lambda k: activity_map[k],
        max_selections=3,
    )

    if st.button("Continue to Pricing →", use_container_width=True, type="primary"):
        st.session_state.selection["activity_ids"] = selected
        set_page("pricing")

