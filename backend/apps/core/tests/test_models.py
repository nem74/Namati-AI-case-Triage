"""Tests for organisations and users. All names are made up."""

import pytest
from django.contrib.auth import get_user_model

from apps.core.models import Organisation, User


def test_user_model_is_core_user() -> None:
    assert get_user_model() is User
    assert User._meta.label == "core.User"


@pytest.mark.django_db
def test_user_has_role_organisation_and_supervisor() -> None:
    organisation = Organisation.objects.create(name="Example Legal Aid", region="Example Region")
    supervisor = User.objects.create_user(
        username="test-supervisor", organisation=organisation, role=User.Role.SUPERVISOR
    )
    paralegal = User.objects.create_user(
        username="test-paralegal", organisation=organisation, supervisor=supervisor
    )

    paralegal.refresh_from_db()

    assert paralegal.role == User.Role.PARALEGAL
    assert paralegal.organisation == organisation
    assert paralegal.supervisor == supervisor
    assert supervisor.role == User.Role.SUPERVISOR
