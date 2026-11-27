"""Flask application for Viraat Hotel and Restaurant."""

import os
import socket
from dataclasses import asdict
from flask import Flask, jsonify, render_template, request

from models import (
    ROOMS,
    build_whatsapp_url,
    get_homepage_context,
    get_room_by_slug,
)

app = Flask(__name__)


def _get_local_network_ip() -> str:
    """Detect the primary LAN IPv4 address for local network access."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect(("8.8.8.8", 80))
            return sock.getsockname()[0]
    except OSError:
        return "127.0.0.1"


@app.route("/", methods=["GET"])
def index():
    """Render the main hotel landing page populated entirely from models.py."""
    context = get_homepage_context()
    return render_template("index.html", **context)


@app.route("/api/whatsapp-booking", methods=["POST"])
def whatsapp_booking():
    """Validate booking fields and return a formatted WhatsApp deep link."""
    payload = request.get_json(silent=True) or request.form.to_dict()
    room_slug = (payload.get("room_slug") or "").strip()
    room = get_room_by_slug(room_slug) if room_slug else None
    room_label = room.name if room else (payload.get("room_name") or "").strip()

    result = build_whatsapp_url(
        phone_number=payload.get("desk_phone"),
        booking_type=(payload.get("booking_type") or "Room Stay").strip(),
        room_name=room_label,
        checkin=(payload.get("checkin") or "").strip(),
        checkout=(payload.get("checkout") or "").strip(),
        guests=(payload.get("guests") or "").strip(),
        guest_name=(payload.get("guest_name") or "").strip(),
        notes=(payload.get("notes") or "").strip(),
    )
    return jsonify({"ok": True, **result})


@app.route("/api/rooms", methods=["GET"])
def list_rooms():
    """Return all room definitions as JSON."""
    return jsonify({"rooms": [asdict(room) for room in ROOMS]})


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    host = os.environ.get("FLASK_HOST", "0.0.0.0")
    port = int(os.environ.get("FLASK_PORT", "5000"))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() in {"1", "true", "yes"}
    lan_ip = _get_local_network_ip()
    print(f" * Local URL:         http://127.0.0.1:{port}")
    print(f" * Local Network URL: http://{lan_ip}:{port}")
    app.run(host=host, port=port, debug=debug, threaded=True)
