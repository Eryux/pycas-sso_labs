# PyCAS-SSO — Django Example

An example project demonstrating how to integrate and use the [pycas-sso](https://github.com/Eryux/pycas-sso) library in a Django application.

## Description

This application showcases Single Sign-On (SSO) authentication with a CAS (Central Authentication Service) server in a Django project, including:

- **CAS authentication** via `CASAuthenticationBackend` and built-in views (`CASLoginView`, `CASLogoutView`, `CASProxyCallbackView`).
- **ASGI / WSGI support**: toggle between synchronous and asynchronous views (`CASLoginViewAsync`, `CASLogoutViewAsync`, `CASProxyCallbackViewAsync`) using the `ASGI_MODE` setting (with Daphne).
- **CAS Proxy support** via `CASProxyMiddleware` and the `CASUserProxy` model.
- **Example pages and endpoints**:
  - `/` — public homepage.
  - `/protected` — protected page requiring authentication.
  - `/login`, `/logout`, `/login/error` — CAS login/logout flow and error page.
  - `/proxy/callback`, `/proxy/ticket`, `/proxy/protected` — CAS proxy ticket demonstration.
  - `/api/auth/session`, `/api/auth/proxy` — Django REST Framework endpoints.

## Requirements

- Python 3.11+
- An accessible CAS server (CAS 2.0 protocol by default)

## Installation

1. **Clone the repository** and navigate to the `django` directory:

   ```bash
   git clone <repository-url>
   cd django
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

   Copy the example settings file and adjust it for your environment:

   ```bash
   cp myapp/settings.py.example myapp/settings.py
   ```

   Update the relevant settings in `myapp/settings.py`:
   - `SECRET_KEY`: a Django secret key.
   - `ALLOWED_HOSTS`: allowed hostnames.
   - `ASGI_MODE`: `True` to enable async views with Daphne, or `False` for synchronous mode.
   - `LOGIN_URL`, `LOGOUT_REDIRECT_URL`: login/logout URLs.
   - `CAS_ENDPOINT`: URL of your CAS server.
   - `CAS_SERVICE_URL` and `CAS_LOGIN_URL`: service URL of your application.
   - `CAS_PROXY_CALLBACK_URL`: callback URL if using CAS proxy mode.

5. **Run database migrations**:

   ```bash
   python manage.py migrate
   ```

6. **Start the development server**:

   ```bash
   python manage.py runserver
   ```

   The application will be available at `http://localhost:8000` (or the configured host/port).

## Documentation & Resources

- **pycas-sso Django documentation**: [https://pycas-sso.readthedocs.io/en/latest/django/index.html](https://pycas-sso.readthedocs.io/en/latest/django/index.html)
- **Official pycas-sso repository**: [https://github.com/Eryux/pycas-sso](https://github.com/Eryux/pycas-sso)
