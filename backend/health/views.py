from __future__ import annotations

from django.core.cache import cache
from django.db import connections
from django.http import HttpRequest, JsonResponse


def live(_request: HttpRequest) -> JsonResponse:
    return JsonResponse({"status": "ok"})


def ready(_request: HttpRequest) -> JsonResponse:
    checks = {
        "database": _database_ready(),
        "cache": _cache_ready(),
    }
    status_code = 200 if all(checks.values()) else 503
    return JsonResponse(
        {"status": "ok" if status_code == 200 else "unavailable", "checks": checks},
        status=status_code,
    )


def _database_ready() -> bool:
    try:
        connections["default"].ensure_connection()
    except Exception:
        return False
    return True


def _cache_ready() -> bool:
    try:
        cache.set("health:ready", "ok", timeout=5)
        cache_ready = cache.get("health:ready") == "ok"
    except Exception:
        return False
    return bool(cache_ready)
