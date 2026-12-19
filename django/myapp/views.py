import json

from django.shortcuts import render
from django.http import HttpResponse, HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from django.conf import settings

from pycas_sso.apps.django.model import CASUserProxy


def homepage(request):
    """Render the public homepage."""
    return render(request, 'homepage.html')


def error_page(request):
    """Render the error page."""
    return render(request, 'error.html')


@login_required
def proxy_get_ticket(request):
    """Retrieve a CAS proxy ticket for the authenticated user and return it as JSON."""
    # Look up the CAS proxy entry linked to the current session and user
    user_proxy = CASUserProxy.objects.get(
        pk = request.session.get(settings.CAS_PROXY_SESSION_FIELD),
        user = request.user
    )

    # Request a proxy ticket for the target service
    data = {
        "proxy_ticket": user_proxy.get_proxy_ticket_for("http://localhost:8000/login")
    }

    return HttpResponse(
        content = json.dumps(data),
        content_type = "application/json"
    )


@login_required(redirect_field_name = 'next')
def protected(request):
    """Render the protected page, requiring an authenticated user."""
    return render(request, 'protected.html')


@login_required
def proxy_protected(request):
    """Return the authenticated user's ID and username as JSON."""
    data = {
        "user_id": request.user.pk,
        "username": request.user.username
    }

    return HttpResponse(
        content = json.dumps(data),
        content_type = "application/json"
    )