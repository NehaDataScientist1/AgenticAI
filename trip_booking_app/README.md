<div align="center">

# 🧳 Trip Booking Streamlit App

### Hyderabad to Goa | Sample data | Payment simulation

![Streamlit](https://img.shields.io/badge/Streamlit-00B8D9?style=flat-square&logo=streamlit&logoColor=white)
![Portfolio theme](https://img.shields.io/badge/Cyberpunk%20AI-7B2FF7?style=flat-square)

</div>

A MakeMyTrip-style demo for a two-day, two-night trip from Hyderabad to Goa. The default route is for two adults, and the itinerary lets the user select one to three experiences. Homestays, food plans and travel information come from the repository's local demo data.

## Run

From the repository root:

```bash
python -m pip install -r trip_booking_app/requirements.txt
python -m streamlit run trip_booking_app/app.py
```

Or from this project directory:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Pages and flow

| Page | What it contains |
|---|---|
| Home | Trip setup and navigation. |
| Packages | Package selection. |
| Homestays | Local homestay choices. |
| Food | Food plan selection. |
| Places | Tourist places and selection of 1–3 experiences. |
| Pricing | Cost breakdown based on selected options and adult count. |
| Payment | Simulated payment flow. |
| Confirmation | Demo booking confirmation. |
| Ticket | Ticket preview/download flow. |

## Dependencies and demo scope

See `requirements.txt` for Streamlit, pandas, Pillow, qrcode and reportlab. Booking, QR and payment behavior is for demonstration; it does not reserve live inventory or process a real payment. The app uses local sample data.
