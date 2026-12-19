# TODO - Trip Booking Streamlit App (MakeMyTrip-style)

- [x] Inspect existing files and keep compatible pieces (current `app.py`, `payment_gateway_demo.py`)

- [x] Create required project structure: `pages/`, `assets/`, `data/`, `utils/`, `styles/`

- [x] Add theme styling (light/dark toggle, glassmorphism cards, gradients, animations)

- [x] Implement session-state model in `utils/state.py`

- [x] Add demo data in `data/goa_data.py`

- [x] Implement payment simulation + QR generation in `utils/payment.py`

- [x] Implement booking id generation + booking persistence (session + optional SQLite) in `utils/booking.py` (+ `utils/db.py` if needed)

- [x] Implement ticket generation (QR + professional layout) and PDF download in `utils/ticket_pdf.py`

- [x] Build pages:

  - [ ] `pages/home.py`
  - [ ] `pages/packages.py`
  - [ ] `pages/homestays.py`
  - [ ] `pages/food.py`
  - [ ] `pages/places.py`
  - [ ] `pages/pricing.py`
  - [ ] `pages/payment.py`
  - [ ] `pages/confirmation.py`
  - [ ] `pages/ticket.py`
- [ ] Replace `trip_booking_app/app.py` with multi-page router + navbar + progress tracker
- [ ] Create/Update `requirements.txt` + `README.md`
- [ ] Generate placeholder images (assets) using Pillow
- [ ] Run full flow test: book → pay success → confirmation → ticket download
- [ ] Final check: no broken imports, app runs with single Streamlit command

