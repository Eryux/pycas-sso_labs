# PyCAS-SSO — Labs & Examples

A collection of example projects demonstrating how to integrate and use the [pycas-sso](https://github.com/Eryux/pycas-sso) library across popular Python web frameworks.

## Overview

Each subdirectory contains a standalone application showcasing Single Sign-On (SSO) authentication against a CAS (Central Authentication Service) server, including login/logout flows, local user session management, and CAS proxy ticket support.

| Framework | Directory | Highlights | Documentation |
| :--- | :--- | :--- | :--- |
| **Django** | [`django/`](./django/README.md) | `CASAuthenticationBackend`, WSGI/ASGI views (`ASGI_MODE` with Daphne), `CASProxyMiddleware`, DRF endpoints | [Django Docs](https://pycas-sso.readthedocs.io/en/latest/django/index.html) |
| **FastAPI** | [`fastapi/`](./fastapi/README.md) | `setup_pycas`, `CASServiceAuthentication`, `CASProxyAuthentication`, async SQLAlchemy + SQLite, Starlette sessions | [FastAPI Docs](https://pycas-sso.readthedocs.io/en/latest/fastapi/index.html) |
| **Flask** | [`flask/`](./flask/README.md) | Flask extension (`cas.init_app`), auth callbacks, `before_app_request` middleware, Flask-SQLAlchemy + SQLite, `@proxy_ticket_required` | [Flask Docs](https://pycas-sso.readthedocs.io/en/latest/example/flask.html) |

## Requirements

- Python 3.11+
- An accessible CAS server (CAS 2.0 protocol by default)

## Getting Started

1. Clone this repository:

   ```bash
   git clone <repository-url>
   cd <repository>
   ```

2. Choose one of the example projects (`django/`, `fastapi/`, or `flask/`) and follow the installation and configuration instructions in its dedicated `README.md`.

## Documentation & Resources

- **Official pycas-sso repository**: [https://github.com/Eryux/pycas-sso](https://github.com/Eryux/pycas-sso)
- **pycas-sso documentation**: [https://pycas-sso.readthedocs.io/en/latest/](https://pycas-sso.readthedocs.io/en/latest/)
