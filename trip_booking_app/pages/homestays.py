import streamlit as st

from data.goa_data import HOMESTAYS
from utils.state import set_page


def render() -> None:
    st.subheader("Safe Homestay Recommendations")

    st.caption("Couple friendly • Family safe • Near beach • WiFi • AC rooms • 24x7 security (demo) ")

    selected = st.session_state.selection.get("package_id")

    cols = st.columns(3)
    for i, hs in enumerate(HOMESTAYS):
        col = cols[i % 3]
        with col:
            st.markdown(
                """<div class='box cardHover' style='padding:14px;'>
                    <div style='font-weight:900;font-size:15px;'>%s</div>
                    <div style='color:var(--muted);margin-top:4px;'>Rating %0.1f/5</div>
                    <div style='margin-top:8px;'><b>₹%s</b>/night</div>
                    <div style='color:var(--muted);font-size:13px;margin-top:8px;'>%s</div>
                    <div style='margin-top:10px;color:var(--muted);font-size:12px;'>
                        %s
                    </div>
                </div>"""
                % (
                    hs.name,
                    hs.rating,
                    f"{hs.price_per_night:,}",
                    hs.description,
                    "<br/>".join([f"• {a}" for a in hs.amenities[:6]]),
                ),
                unsafe_allow_html=True,
            )

            if st.button("Book Now", key=f"book_{hs.id}", use_container_width=True, type="primary"):
                st.session_state.selection["package_id"] = hs.id
                set_page("pricing")

