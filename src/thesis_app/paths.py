from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


def find_repo_root(start: Path | None = None) -> Path:
    current = start or Path.cwd()
    for candidate in [current, *current.parents]:
        if (candidate / ".git").exists():
            return candidate
    return current


@dataclass(frozen=True)
class ProjectPaths:
    root: Path
    dataset_dir: Path
    evaluations_dir: Path
    logs_dir: Path

    @classmethod
    def from_root(cls, root: Path) -> "ProjectPaths":
        return cls(
            root=root,
            dataset_dir=root / "dataset",
            evaluations_dir=root / "Evaluations",
            logs_dir=root / "logs",
        )
