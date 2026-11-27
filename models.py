"""Domain models and structured content store for Viraat Hotel and Restaurant."""

from dataclasses import dataclass
from typing import Dict, List, Optional
from urllib.parse import quote


@dataclass(frozen=True)
class ContactPhone:
    """Represents a direct hotel phone and WhatsApp contact desk."""

    label: str
    display: str
    raw_digits: str
    whatsapp_number: str
    is_primary: bool = False

    @property
    def tel_href(self) -> str:
        return f"tel:+91{self.raw_digits}"

    @property
    def wa_base_url(self) -> str:
        return f"https://wa.me/{self.whatsapp_number}"


@dataclass(frozen=True)
class SocialProfile:
    """Represents an official social media profile."""

    platform: str
    handle: str
    display_handle: str
    url: str


@dataclass(frozen=True)
class NavItem:
    """Navigation link item."""

    label: str
    href: str


@dataclass(frozen=True)
class Room:
    """Hotel room or suite offering."""

    slug: str
    name: str
    category: str
    specs: str
    size_sqft: int
    max_guests: int
    bed_type: str
    price_inr: int
    price_unit: str
    short_description: str
    description: str
    amenities: List[str]
    image: str
    badge: Optional[str] = None


@dataclass(frozen=True)
class Experience:
    """Curated hotel experience card in the bento grid."""

    slug: str
    eyebrow: str
    title: str
    subtitle: str
    image: str
    whatsapp_topic: str
    featured: bool = False


@dataclass(frozen=True)
class DiningHour:
    """Restaurant service hours row."""

    meal: str
    time_range: str
    note: str


@dataclass(frozen=True)
class MenuItem:
    """Sample restaurant dish entry."""

    name: str
    course: str
    description: str
    price_inr: int
    dietary: str


@dataclass(frozen=True)
class Offer:
    """Seasonal stay or dining package card."""

    slug: str
    eyebrow: str
    title: str
    description: str
    highlight: str
    cta_label: str
    whatsapp_topic: str


@dataclass(frozen=True)
class GuestReview:
    """Verified guest testimonial."""

    rating: int
    quote: str
    author: str
    origin: str


@dataclass(frozen=True)
class HighlightRow:
    """Key-value row in the editorial intro section."""

    label: str
    value: str
    href: Optional[str] = None
    external: bool = False


@dataclass(frozen=True)
class FooterColumn:
    """Footer navigation or contact column."""

    heading: str
    links: List[NavItem]


@dataclass(frozen=True)
class HotelProfile:
    """Core identity, location, and contact details for the property."""

    brand_mark: str
    name: str
    short_name: str
    tagline: str
    city: str
    state: str
    full_location: str
    address_line: str
    badge_title: str
    phones: List[ContactPhone]
    instagram: SocialProfile
    copyright_note: str
    currency_symbol: str = "₹"

    @property
    def primary_phone(self) -> ContactPhone:
        for phone in self.phones:
            if phone.is_primary:
                return phone
        return self.phones[0]


HOTEL = HotelProfile(
    brand_mark="Viraat",
    name="Viraat Hotel and Restaurant",
    short_name="Viraat Hotel",
    tagline="Fatehpur's Finest Stay & Dining",
    city="Fatehpur",
    state="Uttar Pradesh",
    full_location="Fatehpur, Uttar Pradesh",
    address_line="Station Road, Civil Lines, Fatehpur, Uttar Pradesh 212601",
    badge_title="Fatehpur's Premier Hotel & Fine Dining",
    phones=[
        ContactPhone(
            label="Reservations & WhatsApp Desk",
            display="+91 99352 09000",
            raw_digits="9935209000",
            whatsapp_number="919935209000",
            is_primary=True,
        ),
        ContactPhone(
            label="Front Desk & Concierge",
            display="+91 91407 37517",
            raw_digits="9140737517",
            whatsapp_number="919140737517",
        ),
        ContactPhone(
            label="Restaurant & Banquet Desk",
            display="+91 76520 56454",
            raw_digits="7652056454",
            whatsapp_number="917652056454",
        ),
    ],
    instagram=SocialProfile(
        platform="Instagram",
        handle="viraat_hotelandrestaurant",
        display_handle="@viraat_hotelandrestaurant",
        url="https://www.instagram.com/viraat_hotelandrestaurant/",
    ),
    copyright_note="2026 · Direct WhatsApp Reservations",
)


SITE_META: Dict[str, str] = {
    "page_title": f"{HOTEL.name} — {HOTEL.full_location}",
    "meta_description": (
        f"Experience {HOTEL.name}, the premier luxury hotel, fine dining restaurant, "
        f"and celebration venue in {HOTEL.full_location}. Book rooms or tables directly on WhatsApp."
    ),
    "header_cta": "Book on WhatsApp",
    "mobile_cta": "Book",
    "menu_open_label": "Open navigation menu",
    "menu_close_label": "Close navigation menu",
    "skip_to_content": "Skip to content",
}


NAV_ITEMS: List[NavItem] = [
    NavItem(label="Stay", href="#rooms"),
    NavItem(label="Experiences", href="#experiences"),
    NavItem(label="Dine", href="#restaurant"),
    NavItem(label="Offers", href="#offers"),
    NavItem(label="Contact", href="#footer"),
]


HERO_DATA: Dict[str, str] = {
    "eyebrow": f"{HOTEL.badge_title.upper()} · {HOTEL.full_location.upper()}",
    "headline_prefix": "Where Fatehpur stays",
    "headline_italic": "in quiet",
    "headline_suffix": "luxury.",
    "image": "https://media.istockphoto.com/id/2263077163/photo/luxury-villa-with-private-infinity-pool-at-sunset.jpg?s=612x612&w=0&k=20&c=adhUDfnZnDBy4scx2Wgxe_ZeRqkDEaelFNVuxUGtI7U=",
    "image_alt": f"{HOTEL.name} courtyard and facade in {HOTEL.full_location}",
}


BOOKING_BAR: Dict[str, object] = {
    "checkin_label": "Check in",
    "checkout_label": "Check out",
    "guests_label": "Guests",
    "room_label": "Room type",
    "guest_name_label": "Your name",
    "guest_name_placeholder": "Optional name",
    "desk_label": "WhatsApp desk",
    "submit_label": "Book on WhatsApp",
    "all_rooms_option": "Any Available Room",
    "guest_options": [
        "1 Guest",
        "2 Guests",
        "3 Guests",
        "4 Guests (Family)",
        "Group / Banquet",
    ],
}


EDITORIAL_INTRO: Dict[str, object] = {
    "eyebrow": f"THE FINEST ADDRESS IN {HOTEL.city.upper()}",
    "headline_prefix": "Calm suites, signature dining, and",
    "headline_italic": "the city's warmest",
    "headline_suffix": "welcome.",
    "body": (
        f"Set in the heart of {HOTEL.full_location}, {HOTEL.name} brings unhurried boutique "
        "hospitality to business travellers, visiting families, and milestone celebrations. "
        "Every stay and table is confirmed personally on WhatsApp in minutes—no middlemen, "
        "no hidden fees, just direct care from our reception desk."
    ),
    "highlights": [
        HighlightRow(label="City", value=HOTEL.full_location),
        HighlightRow(
            label="Instant WhatsApp Booking",
            value=HOTEL.primary_phone.display,
            href=HOTEL.primary_phone.wa_base_url,
            external=True,
        ),
        HighlightRow(
            label="Direct Call Desks",
            value=" · ".join(p.raw_digits for p in HOTEL.phones),
            href=HOTEL.primary_phone.tel_href,
        ),
        HighlightRow(
            label=HOTEL.instagram.platform,
            value=HOTEL.instagram.display_handle,
            href=HOTEL.instagram.url,
            external=True,
        ),
    ],
}


ROOMS_SECTION: Dict[str, str] = {
    "eyebrow": "ACCOMMODATION",
    "title": "Rooms & suites",
    "subtitle": "Thoughtfully designed rooms with plush linen, quiet acoustics, and round-the-clock room service.",
    "cta_all": "Enquire all rooms",
    "cta_all_topic": "All Room Categories Availability",
    "card_cta": "Book",
    "details_cta": "Details",
    "rate_prefix": "From",
    "per_symbol": "/",
}


ROOMS: List[Room] = [
    Room(
        slug="deluxe-room",
        name="Viraat Deluxe Room",
        category="King / Twin",
        specs="280 sq ft · King Bed · City View",
        size_sqft=280,
        max_guests=2,
        bed_type="Plush King Bed",
        price_inr=2800,
        price_unit="night",
        short_description="Warm sandstone tones, crisp cotton linen, and high-speed Wi-Fi for effortless stays.",
        description=(
            "Designed for solo executives and couples visiting Fatehpur, the Deluxe Room pairs "
            "sound-insulated comfort with artisanal timber furniture, rain shower, and morning tea service."
        ),
        amenities=[
            "Complimentary Breakfast",
            "High-Speed Wi-Fi",
            "Smart LED TV",
            "24-Hr In-Room Dining",
            "Tea & Coffee Maker",
        ],
        image="https://images.unsplash.com/photo-1631049307264-da0ec9d70304?auto=format&fit=crop&w=800&q=80",
        badge="Most Popular",
    ),
    Room(
        slug="executive-room",
        name="Executive Heritage Room",
        category="Business",
        specs="340 sq ft · Lounge Nook · Workspace",
        size_sqft=340,
        max_guests=2,
        bed_type="King Bed + Reading Nook",
        price_inr=3600,
        price_unit="night",
        short_description="Refined work desk, bespoke reading chair, and priority express check-in.",
        description=(
            "Ideal for extended business visits in Fatehpur, featuring a sunlit reading corner, "
            "ergonomic desk, curated minibar, and complimentary pressing for two garments per stay."
        ),
        amenities=[
            "Dedicated Work Desk",
            "Complimentary Breakfast",
            "Express Laundry Credit",
            "Rain Shower & Bathrobes",
            "Late Check-Out Request",
        ],
        image="https://images.unsplash.com/photo-1590490360182-c33d82de0e5c?auto=format&fit=crop&w=800&q=80",
    ),
    Room(
        slug="maharaja-suite",
        name="The Viraat Suite",
        category="Signature Suite",
        specs="520 sq ft · Living Lounge · Balcony",
        size_sqft=520,
        max_guests=3,
        bed_type="California King + Sofa Lounge",
        price_inr=5400,
        price_unit="night",
        short_description="Separate living parlour, travertine lounge table, and serene private veranda.",
        description=(
            "Our signature suite offers generous space to host guests or unwind after travel, "
            "complete with a separate living room, welcome fruit platter, and personalised WhatsApp concierge."
        ),
        amenities=[
            "Separate Living Parlour",
            "Private Sit-Out Balcony",
            "Welcome Platter & Mocktails",
            "Complimentary Breakfast for Two",
            "Priority Restaurant Seating",
        ],
        image="https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=800&q=80",
        badge="Best in City",
    ),
    Room(
        slug="family-pavilion",
        name="Royal Family Suite",
        category="Family Stay",
        specs="600 sq ft · Two Queen Beds · Dining Nook",
        size_sqft=600,
        max_guests=4,
        bed_type="Two Plush Queen Beds",
        price_inr=6200,
        price_unit="night",
        short_description="Crafted for families and wedding guests needing comfort, privacy, and space.",
        description=(
            "Built for families travelling together in Uttar Pradesh, offering two queen beds, "
            "spacious wardrobe, family dining nook, and direct proximity to our restaurant and banquet lawns."
        ),
        amenities=[
            "Sleeps Up to 4 Guests",
            "Two Queen Beds",
            "Family Dining Corner",
            "Breakfast Included",
            "Chauffeur & Parking Assistance",
        ],
        image="https://images.unsplash.com/photo-1596394516093-501ba68a0ba6?auto=format&fit=crop&w=800&q=80",
    ),
]


EXPERIENCES_SECTION: Dict[str, str] = {
    "eyebrow": "BEYOND THE ROOM",
    "headline_prefix": "Days shaped by",
    "headline_italic": "warmth,",
    "headline_suffix": "not schedules.",
    "intro": (
        f"From candlelit family dinners to grand weddings and calm corporate retreats, "
        f"{HOTEL.name} anchors the finest hospitality moments in {HOTEL.city}."
    ),
    "cta_label": "Enquire on WhatsApp",
}


EXPERIENCES: List[Experience] = [
    Experience(
        slug="courtyard-dining",
        eyebrow="DINE",
        title="The Courtyard & Terrace",
        subtitle="Evening tandoor aromas, fresh regional flavours, and open-air seating under warm lanterns.",
        image="https://images.unsplash.com/photo-1414235077428-338989a2e8c0?auto=format&fit=crop&w=800&q=80",
        whatsapp_topic="Courtyard & Terrace Dining Inquiry",
        featured=True,
    ),
    Experience(
        slug="banquets-weddings",
        eyebrow="CELEBRATE",
        title="Banquets & Grand Celebrations",
        subtitle="Bespoke wedding receptions, engagements, and milestone gatherings in Fatehpur.",
        image="https://images.unsplash.com/photo-1519167758481-83f550bb49b3?auto=format&fit=crop&w=800&q=80",
        whatsapp_topic="Banquet & Wedding Event Inquiry",
    ),
    Experience(
        slug="concierge-hospitality",
        eyebrow="CONCIERGE",
        title="Direct WhatsApp Hospitality",
        subtitle="Instant room reservations, station pickups, and personal assistance around the clock.",
        image="https://images.unsplash.com/photo-1551632436-cbf8dd35adfa?auto=format&fit=crop&w=800&q=80",
        whatsapp_topic="Concierge & Travel Assistance",
    ),
]


RESTAURANT_SECTION: Dict[str, object] = {
    "eyebrow": "FINE DINING",
    "headline_prefix": "A kitchen rooted in",
    "headline_italic": "heritage",
    "headline_suffix": "and fresh craft.",
    "description": (
        f"Celebrated across {HOTEL.full_location} for authentic North Indian, Awadhi, and "
        "contemporary multi-cuisine dining. Slow-simmered gravies, hand-pulled breads, and "
        "attentive table service in an intimate emerald-and-brass dining room."
    ),
    "image": "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=800&q=80",
    "image_alt": f"Candlelit dining room at {HOTEL.name}",
    "reserve_cta": "Reserve a table",
    "menu_cta": "Sample menu",
    "hours": [
        DiningHour(meal="Breakfast", time_range="7:30 AM – 10:30 AM", note="Included with room stays"),
        DiningHour(meal="Lunch", time_range="12:30 PM – 3:30 PM", note="Family & corporate dining"),
        DiningHour(meal="Dinner", time_range="7:00 PM – 11:00 PM", note="À la carte & candlelit service"),
    ],
    "sample_menu": [
        MenuItem(
            name="Viraat Signature Dal Makhani",
            course="Mains",
            description="24-hour slow-simmered black lentils finished with white butter and cream.",
            price_inr=340,
            dietary="Veg",
        ),
        MenuItem(
            name="Awadhi Subz & Paneer Dum Biryani",
            course="Signature Rice",
            description="Aged basmati layered with saffron, mint, and smoked cottage cheese, served with burhani raita.",
            price_inr=420,
            dietary="Veg",
        ),
        MenuItem(
            name="Tandoori Bhatti Platter",
            course="Starters",
            description="Charcoal-roasted paneer tikka, crispy seekh, and stuffed mushrooms with mint chutney.",
            price_inr=490,
            dietary="Veg",
        ),
        MenuItem(
            name="Royal Zafrani Gulab Jamun",
            course="Desserts",
            description="Warm khoya dumplings poached in cardamom and Kashmiri saffron syrup.",
            price_inr=180,
            dietary="Veg",
        ),
    ],
}


OFFERS_SECTION: Dict[str, str] = {
    "eyebrow": "SEASONAL PACKAGES",
    "title": "Curated stays & direct perks",
    "subtitle": "Book directly via WhatsApp for guaranteed best rates and complimentary upgrades when available.",
}


OFFERS: List[Offer] = [
    Offer(
        slug="direct-whatsapp-rate",
        eyebrow="DIRECT PERK",
        title="The Direct Stay Advantage",
        description="Reserve directly with our front desk on WhatsApp for 10% savings, flexible check-in, and welcome refreshments.",
        highlight="Save 10% · Instant Confirmation",
        cta_label="Claim via WhatsApp",
        whatsapp_topic="Direct Stay Advantage (10% Savings)",
    ),
    Offer(
        slug="corporate-retreat",
        eyebrow="BUSINESS TRAVEL",
        title="Executive Weekday Plan",
        description="Includes Deluxe or Executive room, morning breakfast, high-speed Wi-Fi, and express laundry credits.",
        highlight="From ₹2,800 / night",
        cta_label="Book business stay",
        whatsapp_topic="Executive Weekday Business Plan",
    ),
    Offer(
        slug="family-celebration",
        eyebrow="CELEBRATIONS",
        title="Family Feast & Stay",
        description="Pair a Royal Family Suite with a curated dinner credit at Viraat Restaurant for memorable weekends in Fatehpur.",
        highlight="Suite + ₹1,000 Dining Credit",
        cta_label="Enquire package",
        whatsapp_topic="Family Feast & Stay Package",
    ),
]


REVIEWS_SECTION: Dict[str, str] = {
    "eyebrow": "GUEST VOICES",
    "prev_label": "Previous review",
    "next_label": "Next review",
}


REVIEWS: List[GuestReview] = [
    GuestReview(
        rating=5,
        quote=(
            f"Hands down the cleanest, calmest, and finest hotel in {HOTEL.city}. "
            "Booking directly on WhatsApp took two minutes, and dinner at the restaurant felt truly five-star."
        ),
        author="Aarav & Meera Tiwari",
        origin="Lucknow · Weekend Family Stay",
    ),
    GuestReview(
        rating=5,
        quote=(
            f"Whenever work brings me to {HOTEL.full_location}, {HOTEL.name} is my only choice. "
            "Quiet rooms, warm hospitality, and the best dining room in town."
        ),
        author="Raghavendra Singh",
        origin="Kanpur · Corporate Guest",
    ),
]


FOOTER_COLUMNS: List[FooterColumn] = [
    FooterColumn(
        heading="Stay & Dine",
        links=[
            NavItem(label="Rooms & Suites", href="#rooms"),
            NavItem(label="Viraat Restaurant", href="#restaurant"),
            NavItem(label="Banquets & Events", href="#experiences"),
            NavItem(label="Seasonal Offers", href="#offers"),
        ],
    ),
    FooterColumn(
        heading="Direct Desk",
        links=[
            NavItem(label=phone.display, href=phone.tel_href)
            for phone in HOTEL.phones
        ],
    ),
    FooterColumn(
        heading="Visit & Connect",
        links=[
            NavItem(label=HOTEL.full_location, href="#intro"),
            NavItem(label=HOTEL.instagram.display_handle, href=HOTEL.instagram.url),
            NavItem(label="WhatsApp Concierge", href=HOTEL.primary_phone.wa_base_url),
        ],
    ),
]


FOOTER_DATA: Dict[str, str] = {
    "concierge_eyebrow": "WHATSAPP CONCIERGE",
    "concierge_title": "Prefer a quick callback or custom quote?",
    "concierge_subtitle": "Enter your name and travel dates to open a pre-filled WhatsApp chat with our desk.",
    "input_placeholder": "e.g. Ananya, 12–14 Dec, 2 Guests",
    "submit_label": "Chat on WhatsApp",
    "wordmark": HOTEL.brand_mark,
}


MODALS_TEXT: Dict[str, str] = {
    "room_modal_eyebrow": "DIRECT WHATSAPP RESERVATION",
    "room_modal_cta": "Confirm on WhatsApp",
    "room_modal_amenities": "Included with your stay",
    "room_modal_name_label": "Guest name",
    "room_modal_name_placeholder": "Enter your full name",
    "room_modal_checkin_label": "Check-in date",
    "room_modal_checkout_label": "Check-out date",
    "room_modal_guests_label": "Guests",
    "room_modal_desk_label": "Choose hotel desk",
    "room_modal_notes_label": "Special requests",
    "room_modal_notes_placeholder": "Early check-in, extra bed, airport/station pickup...",
    "menu_modal_eyebrow": f"{HOTEL.short_name.upper()} KITCHEN · SAMPLE MENU",
    "menu_modal_title": "Signature dishes from our dining room",
    "menu_modal_cta": "Reserve a table on WhatsApp",
    "table_modal_eyebrow": "WHATSAPP TABLE RESERVATION",
    "table_modal_title": f"Reserve your table at {HOTEL.name}",
    "table_modal_date_label": "Dining date",
    "table_modal_time_label": "Preferred time",
    "table_modal_time_options": [
        "1:00 PM (Lunch)",
        "2:00 PM (Lunch)",
        "7:30 PM (Dinner)",
        "8:30 PM (Dinner)",
        "9:30 PM (Late Dinner)",
    ],
    "table_modal_guests_label": "Party size",
    "table_modal_party_options": [
        "2 Guests",
        "4 Guests",
        "6 Guests",
        "8+ Family Table",
    ],
    "table_modal_name_label": "Guest name",
    "table_modal_name_placeholder": "Your name",
    "table_modal_cta": "Send table request on WhatsApp",
    "preview_modal_eyebrow": "WHATSAPP MESSAGE READY",
    "preview_modal_title": "Confirm your WhatsApp booking",
    "preview_modal_subtitle": "Review your pre-filled booking message below before opening WhatsApp.",
    "preview_modal_open_cta": "Open WhatsApp now",
    "preview_modal_copy_cta": "Copy message",
    "preview_modal_copied": "Copied!",
    "close_label": "Close",
}


WHATSAPP_CONFIG: Dict[str, str] = {
    "greeting": f"Namaste {HOTEL.name} ({HOTEL.full_location})!",
    "intro_line": "I would like to make a booking enquiry:",
    "closing_line": "Please share availability and confirmation details. Thank you!",
    "default_booking_type": "Room Stay",
    "table_booking_type": "Restaurant Table Reservation",
    "offer_booking_type": "Special Offer Enquiry",
    "concierge_booking_type": "Concierge / Callback Request",
}


def format_whatsapp_message(
    booking_type: str = "Room Stay",
    room_name: str = "",
    checkin: str = "",
    checkout: str = "",
    guests: str = "",
    guest_name: str = "",
    notes: str = "",
) -> str:
    """Create a human-readable pre-filled WhatsApp booking message."""
    lines = [
        WHATSAPP_CONFIG["greeting"],
        f"I would like to make a *{booking_type}* enquiry:",
    ]
    if guest_name.strip():
        lines.append(f"• Guest Name: {guest_name.strip()}")
    if room_name.strip():
        lines.append(f"• Selection: {room_name.strip()}")
    if checkin.strip():
        lines.append(f"• Check-in / Date: {checkin.strip()}")
    if checkout.strip():
        lines.append(f"• Check-out / Time: {checkout.strip()}")
    if guests.strip():
        lines.append(f"• Guests: {guests.strip()}")
    if notes.strip():
        lines.append(f"• Notes: {notes.strip()}")
    lines.append(WHATSAPP_CONFIG["closing_line"])
    return "\n".join(lines)


def build_whatsapp_url(
    phone_number: Optional[str] = None,
    booking_type: str = "Room Stay",
    room_name: str = "",
    checkin: str = "",
    checkout: str = "",
    guests: str = "",
    guest_name: str = "",
    notes: str = "",
) -> Dict[str, str]:
    """Build a pre-filled WhatsApp wa.me deep link and message preview."""
    target = phone_number or HOTEL.primary_phone.whatsapp_number
    digits = "".join(ch for ch in target if ch.isdigit())
    if len(digits) == 10:
        digits = f"91{digits}"
    if not digits:
        digits = HOTEL.primary_phone.whatsapp_number

    message = format_whatsapp_message(
        booking_type=booking_type,
        room_name=room_name,
        checkin=checkin,
        checkout=checkout,
        guests=guests,
        guest_name=guest_name,
        notes=notes,
    )
    return {
        "whatsapp_number": digits,
        "message": message,
        "url": f"https://wa.me/{digits}?text={quote(message)}",
    }


def get_room_by_slug(slug: str) -> Optional[Room]:
    """Return a Room matching the given slug, if present."""
    for room in ROOMS:
        if room.slug == slug:
            return room
    return None


def get_homepage_context() -> Dict[str, object]:
    """Return all structured context required by the Jinja homepage template."""
    return {
        "hotel": HOTEL,
        "meta": SITE_META,
        "nav_items": NAV_ITEMS,
        "hero": HERO_DATA,
        "booking_bar": BOOKING_BAR,
        "intro": EDITORIAL_INTRO,
        "rooms_section": ROOMS_SECTION,
        "rooms": ROOMS,
        "experiences_section": EXPERIENCES_SECTION,
        "experiences": EXPERIENCES,
        "restaurant": RESTAURANT_SECTION,
        "offers_section": OFFERS_SECTION,
        "offers": OFFERS,
        "reviews_section": REVIEWS_SECTION,
        "reviews": REVIEWS,
        "footer_columns": FOOTER_COLUMNS,
        "footer": FOOTER_DATA,
        "modals": MODALS_TEXT,
        "whatsapp_config": WHATSAPP_CONFIG,
    }
