from __future__ import annotations

import json
import os
from pathlib import Path

from edge_deploy_qa.models import Device, ReleaseManifest


def normalize_path(path: str) -> Path:
    normalized = path.replace("\\", os.sep)
    return Path(normalized)


def load_inventory(path: str) -> list[Device]:
    inventory_path = normalize_path(path)
    raw = json.loads(inventory_path.read_text(encoding="utf-8"))
    return [Device(**item) for item in raw["devices"]]


def load_release(path: str) -> ReleaseManifest:
    release_path = normalize_path(path)
    raw = json.loads(release_path.read_text(encoding="utf-8"))
    return ReleaseManifest(**raw)
