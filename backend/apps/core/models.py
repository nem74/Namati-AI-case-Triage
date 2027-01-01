"""Organisations and users."""

import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models


class Organisation(models.Model):
    """An organisation whose paralegals use the system."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255, unique=True)
    region = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        """Return the organisation's name."""
        return self.name


class User(AbstractUser):
    """A person who signs in, with a role in an organisation.

    The organisation can be empty so that createsuperuser works.
    """

    class Role(models.TextChoices):
        """What a user does in their organisation."""

        PARALEGAL = "paralegal", "Paralegal"
        SUPERVISOR = "supervisor", "Supervisor"
        ADMIN = "admin", "Admin"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organisation = models.ForeignKey(Organisation, on_delete=models.PROTECT, null=True, blank=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.PARALEGAL)
    supervisor = models.ForeignKey("self", on_delete=models.SET_NULL, null=True, blank=True)
