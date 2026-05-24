"""
main.py  ← RUN THIS FILE
Entry point for the Job Discovery Foundation.

Usage:
    python main.py
"""

from engine import JobDiscoveryEngine
from utils.helpers import print_banner, print_section


def main():
    print_banner()

    # ── Create engine (mock mode — no API key needed) ──────────
    engine = JobDiscoveryEngine(use_mock=True)

    # ── Demo 1: Search for Python jobs ─────────────────────────
    print_section("All Python Jobs")
    engine.discover(query="python", location="India")

    # ── Demo 2: Full-Time jobs only ─────────────────────────────
    print_section("Full-Time Jobs")
    engine.discover(
        query       = "developer",
        location    = "India",
        filter_type = "Full-Time",
    )

    # ── Demo 3: Remote jobs ─────────────────────────────────────
    print_section("Remote Jobs")
    engine.discover(
        query           = "engineer",
        location        = "India",
        filter_location = "Remote",
    )

    # ── Demo 4: Filter by keyword + save to JSON ────────────────
    print_section("ML / AI Jobs  →  saved to jobs_output.json")
    engine.discover(
        query          = "machine learning",
        location       = "India",
        filter_keyword = "ml",
        save_results   = True,
        output_file    = "jobs_output.json",
    )

    # ── To use LIVE data (needs RapidAPI key): ──────────────────
    # engine = JobDiscoveryEngine(use_mock=False, api_key="YOUR_RAPIDAPI_KEY")
    # engine.discover(query="python developer", location="India")


if __name__ == "__main__":
    main()
