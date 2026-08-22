from __future__ import annotations

from pathlib import Path
from typing import Any

from django.core.management.base import BaseCommand, CommandParser

from providers.importers import ImportRequest, import_football_data_file


class Command(BaseCommand):
    help = "Import Football-Data.co.uk historical CSV results."

    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument("file", type=Path)
        parser.add_argument("--provider", default="FOOTBALL_DATA_UK")
        parser.add_argument("--competition", required=True)
        parser.add_argument("--season", required=True)
        parser.add_argument(
            "--mode",
            choices=("validate", "dry-run", "upsert"),
            default="validate",
        )
        parser.add_argument("--mapping-version", default="v1")

    def handle(self, *args: Any, **options: Any) -> str:
        batch = import_football_data_file(
            ImportRequest(
                file_path=options["file"],
                provider_code=options["provider"],
                competition_code=options["competition"],
                season_label=options["season"],
                mode=options["mode"],
                mapping_version=options["mapping_version"],
            )
        )
        output = batch.summary or str(batch.report)
        self.stdout.write(output)
        return output
