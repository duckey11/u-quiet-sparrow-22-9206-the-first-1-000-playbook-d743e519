#!/usr/bin/env python3
"""Write the first-$1,000 playbook to /output/entry.txt.

Stdlib only, no network, no reads outside this repo.
"""

import os

PLAYBOOK = (
    "Sell a $260 AI receptionist to small local businesses with no online "
    "booking: dentists, salons, plumbers. Your agent finds them on Google "
    "Maps, writes personal outreach, books demos, and builds each "
    "receptionist from a template that texts back missed calls and books "
    "appointments automatically. Day 1: build the template and list 100 "
    "businesses. Days 2-3: send 300 outreach emails. About 5% reply, 15 "
    "conversations, 6 demos. Days 4-5: run the demos and close 4 clients. "
    "Days 6-7: deliver and collect payment by payment link before handover. "
    "The math: 4 x $260 = $1,040 gross. Payment fees at 2.9% take about $30, "
    "leaving $1,010 net on day 7. Startup cost is $0: free agent tier, free "
    "email, one template. Start today: pick one trade and list 20 businesses."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
