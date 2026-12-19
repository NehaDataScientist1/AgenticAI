import streamlit as st
from data.goa_data import FOOD_PLACES
from utils.state import set_page


def render() -> None:
    st.subheader("Good Hygienic Food Recommendations")
    st.caption("Highly rated • Cleanliness-first • Demo map hints (no external calls)")

    cols = st.columns(2)
    for idx, fp in enumerate(FOOD_PLACES):
        with cols[idx % 2]:
            st.markdown(
                """<div class='box cardHover' style='padding:14px;'>
                <div style='display:flex;justify-content:space-between;align-items:flex-start;gap:10px;'>
                  <div style='font-weight:900;'>%s</div>
                  <div style='color:var(--brand2);font-weight:900;font-size:12px;'>%s</div>
                </div>
                <div style='color:var(--muted);margin-top:6px;'>Rating %0.1f/5</div>
                <div style='margin-top:8px;'><b>Approx cost:</b> ₹%s</div>
                <div style='color:var(--muted);font-size:13px;margin-top:8px;'>Cuisines: %s</div>
                <div style='color:var(--muted);font-size:12px;margin-top:10px;'>%s</div>
                <div style='margin-top:12px;display:flex;justify-content:space-between;align-items:center;'>
                  <div style='color:var(--muted);font-size:12px;'>%s</div>
                  <div></div>
                </div>
              </div>"""
                % (
                    fp.name,
                    fp.cleanliness_badge,
                    fp.rating,
                    f"{fp.approx_cost:,}",
                    ", ".join(fp.cuisines),
                    fp.location_info,
                    fp.map_hint,
                ),
                unsafe_allow_html=True,
            )

    st.divider()
    st.subheader("Choose your food plan")

    food_tier = st.radio(
        "Food hygiene tier (demo pricing)",
        options=["hygiene_basic", "hygiene_balanced", "hygiene_premium"],
        index=1,
        format_func=lambda x: {
            "hygiene_basic": "Hygiene Basic (Veg-focused)",
            "hygiene_balanced": "Hygiene Balanced (Veg/Non-veg)",
            "hygiene_premium": "Hygiene Premium (Curated)",
        }[x],
    )

    if st.button("Continue to Places →", use_container_width=True, type="primary"):
        st.session_state.selection["food_plan_id"] = food_tier
        set_page("places")

