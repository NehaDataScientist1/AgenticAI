from dataclasses import dataclass

from .state import ensure_state
from data.goa_data import HOMESTAYS, FOOD_PLACES



@dataclass
class PricingBreakdown:
    flights_cost: int
    hotel_cost: int
    food_cost: int
    local_travel_cost: int
    taxes: int
    total: int


FIXED_NIGHTS = 2
FIXED_TRAVEL_DAYS = 2


def compute_pricing(
    *,
    package_id: str,
    activity_ids: list[str],
    food_plan_id: str,
    adults: int,
    nights: int = FIXED_NIGHTS,
    travel_days: int = FIXED_TRAVEL_DAYS,
) -> PricingBreakdown:
    # Demo pricing model (consistent with requirement example).
    homestay = next(h for h in HOMESTAYS if h.id == package_id)

    # Flights demo (fixed route)
    flights_cost = 12000  # demo

    hotel_cost = homestay.price_per_night * nights

    # Food demo: map to an approximate plan by reusing food_place cost per day per adult.
    # Since our dataset is place-based, we interpret food_plan_id as selecting a cuisine tier.
    food_tier_cost_per_adult_per_day = {
        "hygiene_basic": 950,
        "hygiene_balanced": 1350,
        "hygiene_premium": 1700,
    }.get(food_plan_id, 1350)
    food_cost = food_tier_cost_per_adult_per_day * travel_days * adults

    # Local travel demo based on number of selected activities
    base_local = 900
    activity_multiplier = max(1, min(3, len(activity_ids)))
    local_travel_cost = base_local * activity_multiplier + 1100

    taxes = int(round((flights_cost + hotel_cost + food_cost + local_travel_cost) * 0.06)) + 400

    total = flights_cost + hotel_cost + food_cost + local_travel_cost + taxes

    return PricingBreakdown(
        flights_cost=flights_cost,
        hotel_cost=hotel_cost,
        food_cost=food_cost,
        local_travel_cost=local_travel_cost,
        taxes=taxes,
        total=total,
    )

