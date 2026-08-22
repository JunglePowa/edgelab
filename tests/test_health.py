from __future__ import annotations

import pytest
from django.test import Client


@pytest.mark.django_db
def test_live_endpoint_returns_ok(client: Client) -> None:
    response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response["X-Correlation-ID"]


@pytest.mark.django_db
def test_ready_endpoint_checks_dependencies(client: Client) -> None:
    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "checks": {
            "database": True,
            "cache": True,
        },
    }
