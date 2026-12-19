import streamlit as st

from utils.state import ensure_state, set_page


def inject_css(theme: str) -> None:
    st.markdown(
        f"""
        <style>
        [data-theme='{theme}']{{}}
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Load local css
    try:
        from pathlib import Path

        css_path = Path(__file__).parent / "styles" / "theme.css"
        css = css_path.read_text(encoding="utf-8")
        st.markdown(
            f"""
            <style>
            {css}
            </style>
            """,
            unsafe_allow_html=True,
        )
    except Exception:
        # If file missing, app still runs.
        pass


def render_navbar() -> None:
    st.markdown(
        """
        <div style="display:flex;align-items:center;gap:12px;">
          <div style="font-size:18px;font-weight:800;">
            <span class="brandGradient">TravelBooking</span>
          </div>
          <div style="flex:1"></div>
        </div>
        <hr/>
        """,
        unsafe_allow_html=True,
    )


def progress_tracker() -> None:

    steps = [
        ("home", "Search"),
        ("packages", "Package"),
        ("homestays", "Stay"),
        ("food", "Food"),
        ("places", "Places"),
        ("pricing", "Pricing"),
        ("payment", "Payment"),
        ("confirmation", "Confirm"),
        ("ticket", "Ticket"),
    ]
    current = st.session_state.page

    cols = st.columns(len(steps))
    for i, (key, label) in enumerate(steps):
        done = steps.index((current, next(l for k, l in steps if k == current))) >= 0
        # simple coloring
        if key == current:
            bg = "rgba(37,99,235,0.18)"
            color = "var(--brand1)"
        else:
            bg = "transparent"
            color = "var(--muted)"

        with cols[i]:
            st.markdown(
                f"""
                <div class='step' style='background:{bg};color:{color};text-align:center;font-weight:700;font-size:11px;'>
                  {label}
                </div>
                """,
                unsafe_allow_html=True,
            )


def route_to_page() -> None:
    page = st.session_state.page

    if page == "home":
        from pages.home import render

        render()
    elif page == "packages":
        from pages.packages import render

        render()
    elif page == "homestays":
        from pages.homestays import render

        render()
    elif page == "food":
        from pages.food import render

        render()
    elif page == "places":
        from pages.places import render

        render()
    elif page == "pricing":
        from pages.pricing import render

        render()
    elif page == "payment":
        from pages.payment import render

        render()
    elif page == "confirmation":
        from pages.confirmation import render

        render()
    elif page == "ticket":
        from pages.ticket import render

        render()
    else:
        from pages.home import render

        render()


st.set_page_config(page_title="Trip Booking — Hyd → Goa", layout="wide")
ensure_state()

# theme
with st.sidebar:
    theme = st.radio("Theme", ["light", "dark"], index=0 if st.session_state.theme == "light" else 1)
    st.session_state.theme = theme

inject_css(st.session_state.theme)

render_navbar()
progress_tracker()

# Main routing
route_to_page()


