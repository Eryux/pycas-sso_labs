# PyCAS-SSO — FastAPI Example

An example project demonstrating how to integrate and use the [pycas-sso](https://github.com/Eryux/pycas-sso) Python library in a FastAPI application.

## Description

This application showcases Single Sign-On (SSO) authentication with a CAS (Central Authentication Service) server in an asynchronous FastAPI project, including:

- **CAS authentication** via `setup_pycas`, `CASServiceAuthentication`, and helper utilities (`get_login_url`, `get_logout_url`).
- **Session management** using Starlette's `SessionMiddleware` and local user persistence with async SQLAlchemy and SQLite (`aiosqlite`).
- **CAS Proxy support** via `CASProxyAuthentication`, `get_proxy_ticket`, and the `UserProxy` model (`pgtIou` / `pgtId` storage).
- **Automatic database initialization** on startup via the FastAPI `lifespan` handler.
- **Example pages and endpoints**:
  - `/` — public homepage.
  - `/protected` — protected page requiring an authenticated user.
  - `/auth/login` — initiates the CAS login redirect.
  - `/auth/redirect` — CAS service callback that validates the ticket, creates/updates the user, stores `pgtIou`, and opens the session.
  - `/auth/callback` — CAS proxy callback storing the `pgtIou` / `pgtId` mapping.
  - `/auth/logout` — clears the local session and redirects to CAS logout.
  - `/api/proxy/ticket` — returns a CAS proxy ticket as JSON for the authenticated user.
  - `/api/proxy/protected` — API endpoint validating a proxy ticket from request headers (`X-CAS-Ticket`) and returning user info as JSON.

## Requirements

- Python 3.11+
- An accessible CAS server (CAS 2.0 protocol by default)

## Installation

1. **Clone the repository** and navigate to the `fastapi` directory:

   ```bash
   git clone <repository-url>
   cd fastapi
   ```

2. **Create and activate a virtual environment**:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the application**:

   Update the CAS settings in `myapp/config.py`:
   - `cas_endpoint`: URL of your CAS server.
   - `cas_service_url` and `cas_login_url`: service redirect URL of your application (e.g., `http://localhost:8000/auth/redirect`).
   - `cas_logout_redirect_url`: URL to redirect to after CAS logout.
   - `cas_proxy_callback_url`: callback URL if using CAS proxy mode (e.g., `http://localhost:8000/auth/callback`).
   - `cas_client_kwargs`: HTTP client options (e.g., SSL verification settings).

   Also update the `secret_key` passed to `SessionMiddleware` in `myapp/main.py` before deploying or sharing your environment.

5. **Start the development server**:

   The entrypoint (`myapp.main:app`) is declared in `pyproject.toml`, so you can run:

   ```bash
   fastapi dev
   ```

   Or with Uvicorn directly:

   ```bash
   uvicorn myapp.main:app --reload
   ```

   Database tables are created automatically on startup. The application will be available at `http://localhost:8000` (or the configured host/port).

## Documentation & Resources

- **pycas-sso FastAPI documentation**: [https://pycas-sso.readthedocs.io/en/latest/fastapi/index.html](https://pycas-sso.readthedocs.io/en/latest/fastapi/index.html)
- **Official pycas-sso repository**: [https://github.com/Eryux/pycas-sso](https://github.com/Eryux/pycas-sso)
