# CodeAlpha Shop

A full-stack e-commerce store built with **Django** (backend) and **HTML / CSS / JavaScript** (frontend).

## Features

- **Product catalog** — categories, search, pagination, stock badges, related products
- **Product detail page** — full description, price, stock, add-to-cart form
- **Session-based shopping cart** — add / update / remove items with live stock checks
- **Order processing** — checkout form, atomic order creation, stock decrement, order history & detail
- **User registration & login** — create account, sign in/out, auto-login after register
- **Accounts** — order history linked to logged-in user
- **Admin** — Django admin with products, categories, and orders
- **Tests** — model, view, cart, and checkout-flow coverage

## Quick start

```bash
# 1. Unzip and enter the project
unzip CodeAlpha_EcommerceStore_fixed.zip
cd CodeAlpha_EcommerceStore

# 2. (Recommended) virtual environment
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Database is already migrated and seeded in this package.
#    If you prefer a clean DB:
#    rm -f db.sqlite3
#    python manage.py migrate
#    python manage.py seed_data
#    python manage.py createsuperuser

# 5. Run the server
python manage.py runserver
```

Open **http://127.0.0.1:8000/**

### Demo accounts (included)

| Role     | Username | Password  |
|----------|----------|-----------|
| Admin    | `denzelmnyanda` | `Admin@011` |
| Customer | `demo`   | `demo123` |

Admin panel: **http://127.0.0.1:8000/admin/**

## What was fixed

The original zip was missing **database migrations** for the `shop` and `orders` apps, so `migrate` only created Django’s built-in tables and the app crashed on first use. This package includes:

- `shop/migrations/0001_initial.py`
- `orders/migrations/0001_initial.py`
- Pre-migrated SQLite DB with sample products
- Demo users (`denzelmnyanda` / `demo`)
- `ALLOWED_HOSTS = ['*']` for local/dev use
- Unix line endings (CRLF cleaned)

## Project structure

```
ecommerce/     project settings, root urls
shop/          products, categories, search, seed_data command
cart/          session-based shopping cart
orders/        checkout, order history, order detail
accounts/      registration (login/logout via Django auth)
templates/     base layout, auth templates, error pages
static/css/    custom styling
```

## Running tests

```bash
python manage.py test
```

## Notes

- Uses SQLite by default (zero config).
- `DEBUG = True` and the included `SECRET_KEY` are for local development only.
- Frontend is plain HTML templates + Bootstrap 5 + custom CSS; cart/order logic is server-side Django (no separate SPA required).



## Creating an account

1. Open http://127.0.0.1:8000/accounts/register/
2. Fill in **username**, **email**, and **password** (min. 6 characters; passwords must match).
3. Click **Create account** — you are logged in automatically.

If registration fails, the form shows the reason (username taken, passwords don’t match, password too short, etc.).

You can also use the included demo accounts without registering:

| Username | Password  |
|----------|-----------|
| `demo`   | `demo123` |
| `denzelmnyanda` | `Admin@011` |

## Auth routes

| Action       | URL                     |
|--------------|-------------------------|
| Register     | `/accounts/register/`   |
| Login        | `/accounts/login/`      |
| Logout       | `/accounts/logout/` (POST) |
| My Orders    | `/orders/history/`      |

After registration you are logged in automatically. Checkout requires login.
