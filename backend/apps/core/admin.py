"""Admin pages for organisations and users."""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from apps.core.models import Organisation, User


@admin.register(Organisation)
class OrganisationAdmin(admin.ModelAdmin):
    """Admin page for organisations."""

    list_display = ("name", "region", "created_at")
    search_fields = ("name",)


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    """Django's user admin, plus organisation, role and supervisor."""

    fieldsets = (
        *(DjangoUserAdmin.fieldsets or ()),
        ("Organisation", {"fields": ("organisation", "role", "supervisor")}),
    )
    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "is_staff",
        "organisation",
        "role",
        "supervisor",
    )
    list_select_related = ("organisation", "supervisor")
