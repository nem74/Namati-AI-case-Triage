"""URL routes: admin, the health page and the sample background job."""

from django.contrib import admin
from django.urls import path

from apps.core import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("health", views.health, name="health"),
    path("ping", views.start_ping, name="start-ping"),
    path("ping/<str:job_id>", views.get_ping, name="get-ping"),
]
