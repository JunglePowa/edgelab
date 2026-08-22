from __future__ import annotations

import uuid

from matches.models import Match


def get_match(match_id: uuid.UUID) -> Match:
    return Match.objects.get(id=match_id)
