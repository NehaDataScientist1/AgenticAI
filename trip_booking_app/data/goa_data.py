from dataclasses import dataclass


@dataclass
class Homestay:
    id: str
    name: str
    rating: float
    price_per_night: int
    amenities: list[str]
    description: str
    image_label: str  # placeholder label


@dataclass
class FoodPlace:
    id: str
    name: str
    rating: float
    approx_cost: int
    cleanliness_badge: str
    cuisines: list[str]
    location_info: str
    map_hint: str  # placeholder
    image_label: str


@dataclass
class TouristPlace:
    id: str
    name: str
    description: str
    image_label: str
    best_time: str


HOMESTAYS: list[Homestay] = [
    Homestay(
        id="hs_calangute_baga",
        name="Calangute/Baga Safe Homestay",
        rating=4.6,
        price_per_night=5200,
        amenities=["24x7 security", "WiFi", "AC rooms", "Near beach", "Couple friendly", "Family safe"],
        description="Well-lit locality with prompt host support and hygienic housekeeping practices.",
        image_label="homestay-calangute",
    ),
    Homestay(
        id="hs_panaji_altinho",
        name="Panaji Heritage Safe Stay",
        rating=4.7,
        price_per_night=6500,
        amenities=["Verified hosts", "Quiet neighborhood", "Housekeeping", "WiFi", "Family safe", "Easy access"],
        description="A calm, secure stay with easy access to pharmacies, markets, and key attractions.",
        image_label="homestay-panaji",
    ),
    Homestay(
        id="hs_north_premium",
        name="Premium Clean & Safe Homestay (North Goa)",
        rating=4.8,
        price_per_night=8200,
        amenities=["Filtered water", "Tidy linen policy", "WiFi", "AC rooms", "Curated hygienic dining partners", "24x7 support"],
        description="Higher cleanliness standards, carefully chosen local partners for dining.",
        image_label="homestay-premium",
    ),
    Homestay(
        id="hs_bicholim_verification",
        name="Bicholim Verified Family Stay",
        rating=4.5,
        price_per_night=4300,
        amenities=["Family safe", "Spacious rooms", "Clean kitchen", "WiFi", "Parking", "24x7 local help"],
        description="Verified, family-friendly stay ideal for travelers who want a hygienic base.",
        image_label="homestay-bicholim",
    ),
]


FOOD_PLACES: list[FoodPlace] = [
    FoodPlace(
        id="fp_chef_house",
        name="Chef’s House (Goan Hygiene Choice)",
        rating=4.7,
        approx_cost=1800,
        cleanliness_badge="★ Clean Counters",
        cuisines=["Goan veg", "Non-veg", "Seafood (as available)"],
        location_info="Near Candolim/Calangute belt",
        map_hint="Open in maps: Calangute",
        image_label="food-chefs-house",
    ),
    FoodPlace(
        id="fp_basil_thali",
        name="Basil Thali & Fresh Eats",
        rating=4.6,
        approx_cost=1400,
        cleanliness_badge="✓ Hygienic Utensils",
        cuisines=["Veg", "Tandoor", "Fresh thali"],
        location_info="Panaji-friendly routes",
        map_hint="Open in maps: Panaji",
        image_label="food-basil-thali",
    ),
    FoodPlace(
        id="fp_portuguese_bites",
        name="Portuguese Bites (Curated Hygiene)",
        rating=4.8,
        approx_cost=2200,
        cleanliness_badge="♛ Hygiene Rated",
        cuisines=["Veg", "Non-veg", "Portuguese-style"],
        location_info="Near Old Goa heritage streets",
        map_hint="Open in maps: Old Goa",
        image_label="food-portuguese",
    ),
    FoodPlace(
        id="fp_seaside_snacks",
        name="Seaside Snacks & Steamy Meals",
        rating=4.4,
        approx_cost=1100,
        cleanliness_badge="★ Freshly Cooked",
        cuisines=["Snacks", "Fast meals", "Veg options"],
        location_info="Beachside quick bites",
        map_hint="Open in maps: Baga",
        image_label="food-seaside-snacks",
    ),
]


TOURIST_PLACES: list[TouristPlace] = [
    TouristPlace(
        id="tp_baga",
        name="Baga Beach",
        description="Vibrant beach atmosphere with scenic evening views and popular shacks.",
        image_label="place-baga",
        best_time="Sunset / early evening",
    ),
    TouristPlace(
        id="tp_calangute",
        name="Calangute Beach",
        description="Classic North Goa beach with lively ambience and clear coastal stretches.",
        image_label="place-calangute",
        best_time="Morning to late afternoon",
    ),
    TouristPlace(
        id="tp_dudhsagar",
        name="Dudhsagar Falls",
        description="Majestic waterfall experience on a day trip; follow guide safety near the falls.",
        image_label="place-dudhsagar",
        best_time="Monsoon / after rains",
    ),
    TouristPlace(
        id="tp_fort_aguada",
        name="Fort Aguada",
        description="Historic fort with panoramic Arabian Sea views and an unforgettable sunset walk.",
        image_label="place-aguada",
        best_time="Golden hour",
    ),
    TouristPlace(
        id="tp_bom_jesus",
        name="Basilica of Bom Jesus",
        description="Heritage basilica with rich history and peaceful architecture.",
        image_label="place-bom-jesus",
        best_time="Late morning",
    ),
    TouristPlace(
        id="tp_anjuna",
        name="Anjuna Beach",
        description="Relaxed vibe with art markets (seasonal) and a laid-back coastline.",
        image_label="place-anjuna",
        best_time="Morning",
    ),
]

