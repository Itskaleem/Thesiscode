from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from .paths import ProjectPaths, find_repo_root


ENV_KEYS = (
    "THESIS_ROOT",
    "DATASET_DIR",
    "EVALUATIONS_DIR",
    "LOG_DIR",
    "LOG_FILE",
    "LOG_LEVEL",
)


def _parse_env_line(line: str) -> tuple[str, str] | None:
    stripped = line.strip()
    if not stripped or stripped.startswith("#") or "=" not in stripped:
        return None
    key, value = stripped.split("=", 1)
    return key.strip(), value.strip().strip('"').strip("'")


def load_env_file(path: Path) -> None:
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        parsed = _parse_env_line(line)
        if parsed is None:
            continue
        key, value = parsed
        if key and key not in os.environ:
            os.environ[key] = value


def _resolve_path(value: str | None, root: Path, default: Path) -> Path:
    if not value:
        return default
    candidate = Path(value)
    if not candidate.is_absolute():
        candidate = root / candidate
    return candidate


@dataclass(frozen=True)
class Settings:
    root: Path
    dataset_dir: Path
    evaluations_dir: Path
    logs_dir: Path
    log_level: str
    log_file: Path

    @classmethod
    def from_env(cls) -> "Settings":
        root = Path(os.getenv("THESIS_ROOT", ""))
        if not root.as_posix():
            root = find_repo_root()
        else:
            root = root.expanduser().resolve()

        load_env_file(root / ".env")

        defaults = ProjectPaths.from_root(root)
        dataset_dir = _resolve_path(os.getenv("DATASET_DIR"), root, defaults.dataset_dir)
        evaluations_dir = _resolve_path(
            os.getenv("EVALUATIONS_DIR"), root, defaults.evaluations_dir
        )
        logs_dir = _resolve_path(os.getenv("LOG_DIR"), root, defaults.logs_dir)
        log_file = _resolve_path(
            os.getenv("LOG_FILE"), root, logs_dir / "thesis_app.log"
        )
        log_level = os.getenv("LOG_LEVEL", "INFO")

        return cls(
            root=root,
            dataset_dir=dataset_dir,
            evaluations_dir=evaluations_dir,
            logs_dir=logs_dir,
            log_level=log_level,
            log_file=log_file,
        )


def settings_summary(settings: Settings) -> Iterable[tuple[str, str]]:
    return (
        ("root", str(settings.root)),
        ("dataset_dir", str(settings.dataset_dir)),
        ("evaluations_dir", str(settings.evaluations_dir)),
        ("logs_dir", str(settings.logs_dir)),
        ("log_level", settings.log_level),
        ("log_file", str(settings.log_file)),
    )
