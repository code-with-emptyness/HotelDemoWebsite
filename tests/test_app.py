"""Tests for Viraat Hotel and Restaurant Flask application and models."""

from pathlib import Path

import pytest

from app import app
from models import HOTEL, ROOMS, build_whatsapp_url


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_homepage_renders_all_model_data(client):
    response = client.get("/")
    assert response.status_code == 200
    html = response.get_data(as_text=True)

    assert HOTEL.name in html
    assert HOTEL.full_location in html
    assert HOTEL.instagram.handle in html
    for phone in HOTEL.phones:
        assert phone.raw_digits in html or phone.display in html
    for room in ROOMS:
        assert room.name in html


def test_templates_contain_no_hardcoded_hotel_details():
    templates_dir = Path(__file__).resolve().parent.parent / "templates"
    forbidden_literals = [
        "Viraat",
        "Fatehpur",
        "9935209000",
        "9140737517",
        "7652056454",
        "viraat_hotelandrestaurant",
    ]
    for template_file in templates_dir.glob("*.html"):
        content = template_file.read_text(encoding="utf-8")
        for literal in forbidden_literals:
            assert literal not in content, f"Hardcoded '{literal}' found in {template_file.name}"


def test_rooms_api_endpoint(client):
    response = client.get("/api/rooms")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data["rooms"]) == len(ROOMS)


def test_whatsapp_booking_endpoint(client):
    response = client.post(
        "/api/whatsapp-booking",
        json={
            "booking_type": "Room Stay",
            "room_slug": "maharaja-suite",
            "checkin": "2026-12-10",
            "checkout": "2026-12-12",
            "guests": "2 Guests",
            "guest_name": "Ananya",
            "desk_phone": "9140737517",
        },
    )
    assert response.status_code == 200
    data = response.get_json()
    assert data["ok"] is True
    assert data["whatsapp_number"] == "919140737517"
    assert data["url"].startswith("https://wa.me/919140737517?text=")
    assert "The Viraat Suite" in data["message"]
    assert "Ananya" in data["message"]


def test_build_whatsapp_url_defaults_to_primary_phone():
    result = build_whatsapp_url(booking_type="Table Reservation", guest_name="Vikram")
    assert result["whatsapp_number"] == HOTEL.primary_phone.whatsapp_number
    assert "Vikram" in result["message"]
