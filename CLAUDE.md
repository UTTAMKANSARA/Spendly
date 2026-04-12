# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Spendly — A Flask-based personal expense tracking web application. This is a student project with features being implemented incrementally across steps.

## Tech Stack

- **Backend:** Flask 3.1.3 (Python)
- **Database:** SQLite (via `database/db.py`)
- **Frontend:** Jinja2 templates, vanilla JavaScript, CSS
- **Testing:** pytest 8.3.5, pytest-flask 1.3.0

## Commands

```bash
# Run the application
python app.py

# Run tests
pytest

# Install dependencies
pip install -r requirements.txt
```

## Architecture

```
expense-tracker/
├── app.py              # Flask app, route definitions
├── database/
│   └── db.py           # Database layer (get_db, init_db, seed_db)
├── static/
│   ├── css/
│   │   ├── style.css   # Global styles
│   │   └── landing.css # Landing page styles
│   └── js/
│       └── main.js     # Frontend JavaScript
└── templates/
    ├── base.html       # Base template (navbar, footer)
    ├── landing.html    # Homepage
    ├── login.html      # Login page
    ├── register.html   # Registration page
    ├── terms.html      # Terms and Conditions
    └── privacy.html    # Privacy Policy
```

## Implementation Status

**Completed:**
- Landing page with hero section and features
- Authentication UI (login/register pages)
- Legal pages (Terms, Privacy)
- Database module stub (`database/db.py`)

**In Progress / Coming:**
- Step 3: Logout functionality
- Step 4: User profile page
- Step 7: Add expense feature
- Step 8: Edit expense feature
- Step 9: Delete expense feature

## Database Module

The `database/db.py` file is the single source of truth for database operations. It should export:
- `get_db()` — Returns a SQLite connection with `row_factory` and foreign keys enabled
- `init_db()` — Creates all tables using `CREATE TABLE IF NOT EXISTS`
- `seed_db()` — Inserts sample development data

## Testing

Tests use pytest with the pytest-flask extension. Run all tests with `pytest`, or run a single test with `pytest -k test_name`.
