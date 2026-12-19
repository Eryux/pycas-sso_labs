# PyCAS-SSO — Flask Example

An example project demonstrating how to integrate and use the [pycas-sso](https://github.com/Eryux/pycas-sso) library in a Flask application.

## Description

This application showcases Single Sign-On (SSO) authentication with a CAS (Central Authentication Service) server in a Flask project, including:

- **CAS authentication** via the `pycas-sso` Flask extension (`cas.init_app(app)`) and configurable callbacks (`CAS_VALIDATE_FUNC`, `CAS_LOGIN_CALLBACK`, `CAS_LOGOUT_CALLBACK`).
- **Session management & persistence** using Flask sessions, a `before_app_request` middleware (`myapp/auth.py`) loading `g.user`, and Flask-SQLAlchemy with SQLite.
- **CAS Proxy support** via `CAS_PROXY_CALLBACK`, `get_backend().get_proxy_ticket(...)`, the `@proxy_ticket_required` decorator, and the `UserProxy` model (`pgt_iou` / `pgt_id` storage).
- **Example pages and endpoints**:
  - `/` — public homepage.
  - `/protected` — protected page requiring authentication (redirects to CAS login if unauthenticated).
  - `/auth/cas/login`, `/auth/cas/proxy/callback` — CAS endpoints configured via `AppConfig`.
  - `/auth/error` — authentication error page.
  - `/proxy/ticket` — returns a CAS proxy ticket for the authenticated user.
  - `/proxy/protected` — endpoint protected by `@proxy_ticket_required` returning the proxy-authenticated username.

## Requirements

- Python 3.11+
- An accessible CAS server (CAS 2.0 protocol by default)

## Installation

1. **Clone the repository** and navigate to the `flask` directory:

   ```bash
   git clone <repository-url>
   cd flask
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

   Update the settings in `myapp/settings.py` (`AppConfig`):
   - `CAS_ENDPOINT`: URL of your CAS server.
   - `CAS_SERVICE_URL` and `CAS_LOGIN_URL`: service URL of your application (e.g., `http://localhost:8000/auth/cas/login`).
   - `CAS_CLIENT_HTTPLIB`: HTTP client backend (`"httpx"` or `"requests"` — note that `requirements.txt` installs `pycas-sso[requests]`).
   - `CAS_CLIENT_KWARGS`: HTTP client options (e.g., SSL verification settings).
   - `CAS_LOGOUT_REDIRECT_URL`: URL to redirect to after CAS logout.
   - `CAS_PROXY_CALLBACK_URL`: callback URL if using CAS proxy mode (e.g., `http://localhost:8000/auth/cas/proxy/callback`).

   Also update `app.secret_key` in `myapp/main.py` before deploying or sharing your environment.

5. **Initialize the database**:

   ```bash
   python setup.py
   ```

6. **Start the development server**:

   ```bash
   flask --app myapp.main run --host=0.0.0.0 --port=8000
   ```

   The application will be available at `http://localhost:8000` (or the configured host/port).

## Documentation & Resources

- **pycas-sso Flask documentation**: [https://pycas-sso.readthedocs.io/en/latest/flask/index.html](https://pycas-sso.readthedocs.io/en/latest/flask/index.html)
- **Official pycas-sso repository**: [https://github.com/Eryux/pycas-sso](https://github.com/Eryux/pycas-sso)
