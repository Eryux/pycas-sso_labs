"""
URL configuration for myapp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings

from pycas_sso.apps.django.views import (
    CASLoginView, CASLogoutView, CASProxyCallbackView,
    CASLoginViewAsync, CASLogoutViewAsync, CASProxyCallbackViewAsync
)

from myapp import views
from myapp.rest import SessionView, ProxyTicketView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('proxy/protected', views.proxy_protected, name='proxy/protected'),
    path('proxy/ticket', views.proxy_get_ticket, name='proxy/ticket'),
    path('login/error', views.error_page, name='login/error'),
]

if settings.ASGI_MODE:
    urlpatterns = urlpatterns + [
        path('proxy/callback', CASProxyCallbackViewAsync.as_view(), name='proxy/callback'),
        path('logout', CASLogoutViewAsync.as_view(), name='logout'),
        path('login', CASLoginViewAsync.as_view(), name='login'),
    ]
else:
    urlpatterns = urlpatterns + [
        path('proxy/callback', CASProxyCallbackView.as_view(), name='proxy/callback'),
        path('logout', CASLogoutView.as_view(), name='logout'),
        path('login', CASLoginView.as_view(), name='login'),
    ]

urlpatterns = urlpatterns + [
    path('api/auth/session', SessionView.as_view(), name='api/auth/session'),
    path('api/auth/proxy', ProxyTicketView.as_view(), name='api/auth/proxy'),
    path('protected', views.protected, name='protected'),
    path('', views.homepage, name='homepage')
]
