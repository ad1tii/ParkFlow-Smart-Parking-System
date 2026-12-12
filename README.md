# ParkFlow – Smart Parking System

A full-stack parking lot management web app built with **Python, Flask and SQLite**, where every core feature runs on a **data structure or algorithm implemented from scratch** (no built-in shortcuts).

Staff can register and log in, park and exit vehicles, manage a waiting queue when the lot is full, search and sort records, take payments, and view reports.

## Features

- **Staff authentication**: registration and login with hashed passwords (Werkzeug)
- **Live dashboard**: occupied and free slots across a 20-slot lot
- **Vehicle entry and exit**: automatic slot allocation and fee calculation
- **Waiting queue**: when the lot is full, the next waiting vehicle gets the freed slot automatically
- **Search and sort**: look up vehicles and order records by any field
- **Payments and reports**: fee collection and parking history

## Security

- Passwords hashed with Werkzeug; login lockout after 5 failed attempts in 15 minutes
- CSRF tokens on every form and on logout
- Entry time, vehicle type and payment method validated on the server
- Debug mode off by default (enable with `FLASK_DEBUG=1` for local development only)

Registration is open so anyone can try the demo. A real deployment would restrict who can create staff accounts.

## Data structures and algorithms used

| Phase | Concept | Where it is used in ParkFlow |
|---|---|---|
| 1 – Linear | Linked list (insert / delete / traverse) | Vehicle records |
| | Stack (linked-list based) | Completed parking history |
| | Queue (linked-list based) | Waiting vehicles when the lot is full |
| | Infix → postfix conversion and evaluation (stack) | Cross-checking the fee tariff in the built-in verification |
| 2 – Hierarchical and graph | Binary tree, binary search tree | Parking slot organisation and lookup |
| | Graph (BFS / DFS) | Parking lot layout and slot navigation |
| 3 – Searching and sorting | Linear search, binary search | Vehicle record search |
| | Merge sort, quick sort (with timing comparison) | Sorting parking records |
| 4 – Problem solving | Greedy | Allocating slots to waiting vehicles |
| | Dynamic programming (bottom-up, `fee[m] = fee[m-60] + 20`) | Parking fee calculation |
| | Backtracking | Slot assignment under constraints |

All of these live in [`smart_parking.py`](smart_parking.py).

## Project structure

```
├── smart_parking.py          # Core DSA implementations and database logic
├── flask_app/
│   ├── app.py                # Flask routes (auth, parking, queue, search, payments, reports)
│   ├── dsa_verification.py   # Runs the DSA layer against live app data
│   ├── templates/            # Jinja2 HTML pages
│   └── static/style.css
├── phase1_demo.py … phase4_demo.py   # Interactive terminal demos for each DSA phase
└── requirements.txt
```

## Running locally

```bash
git clone https://github.com/ad1tii/ParkFlow-Smart-Parking-System.git
cd ParkFlow-Smart-Parking-System
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python flask_app/app.py
```

Then open http://127.0.0.1:5000 and register a staff account. The SQLite database (`parking.db`) is created automatically on first run. For a fixed session key, set the `FLASK_SECRET_KEY` environment variable; otherwise a random key is generated once and kept in a local `.secret_key` file.

To try a data structure on its own in the terminal:

```bash
python phase1_demo.py   # linked list, stack, queue, expressions
python phase2_demo.py   # trees and graphs
python phase3_demo.py   # searching and sorting
python phase4_demo.py   # greedy, DP, backtracking
```

## Tech stack

Python · Flask · SQLite · Jinja2 · HTML/CSS
