"""Vercel serverless entry point – exposes the Flask WSGI app."""

import os
import sys

# Ensure the project root is on the Python path so `app` and `models` resolve.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app  # noqa: E402  – Vercel looks for an `app` WSGI callable
