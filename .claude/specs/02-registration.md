# Spec: Registration

## Overview

Implement the user registration functionality for the Spendly application. This feature allows new users to create an account by providing their name, email, and password. The registration form will validate input, hash passwords securely using werkzeug, and store user credentials in the database. This is a critical step that enables user authentication and personalized expense tracking.

## Depends on

- Step 1 (Database Setup) — users table must exist with correct schema

## Routes

- `POST /register` — Handle registration form submission — public

## Database changes

- No database changes — users table from Step 1 is sufficient

## Templates

- **Modify:** `templates/register.html`
  - Add form with fields: name, email, password, confirm password
  - Add CSRF token input
  - Add error message display area
  - Add success/redirect handling
  - Form action: POST to /register
  - Method: POST

## Files to change

- `app.py` — Add POST route handler for /register
- `templates/register.html` — Add registration form with validation

## Files to create

- None

## New dependencies

- No new dependencies

## Rules for implementation

- No SQLAlchemy or ORMs
- Parameterised queries only — never use string formatting in SQL
- Passwords hashed with werkzeug's `generate_password_hash`
- Use CSS variables — never hardcode hex values
- All templates extend `base.html`
- Validate that password and confirm password match
- Validate email format before insertion
- Check for existing email before inserting — show error if taken
- Redirect to login page on successful registration
- Use Flask's `request` object for POST data
- Use `redirect` and `url_for` for post-redirect-get pattern

## Definition of done

- [ ] Registration form displays with name, email, password, confirm password fields
- [ ] Form validates that all fields are filled
- [ ] Form validates email format
- [ ] Form validates password matches confirm password
- [ ] Duplicate email is rejected with error message
- [ ] Successful registration creates user in database with hashed password
- [ ] User is redirected to login page after successful registration
- [ ] Password is never stored in plain text
- [ ] All SQL queries use parameterized statements
- [ ] Error messages display in the template
