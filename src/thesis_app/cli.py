from __future__ import annotations

import argparse
import logging
from pathlib import Path

from .config import Settings, settings_summary
from .logging_config import configure_logging

logger = logging.getLogger("thesis_app")


def _list_notebooks(settings: Settings) -> list[Path]:
    if not settings.evaluations_dir.exists():
        return []
    return sorted(settings.evaluations_dir.glob("**/*.ipynb"))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Utilities for managing thesis experiments and datasets.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("info", help="Show resolved configuration paths.")
    subparsers.add_parser("list-notebooks", help="List evaluation notebooks.")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    settings = Settings.from_env()
    configure_logging(settings)

    if args.command == "info":
        for key, value in settings_summary(settings):
            print(f"{key}: {value}")
        return 0

    if args.command == "list-notebooks":
        notebooks = _list_notebooks(settings)
        if not notebooks:
            logger.warning("No notebooks found in %s", settings.evaluations_dir)
            return 1
        for notebook in notebooks:
            print(notebook.relative_to(settings.root))
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
