from __future__ import annotations

import uuid

from teams.models import Team


def get_team(team_id: uuid.UUID) -> Team:
    return Team.objects.get(id=team_id)
