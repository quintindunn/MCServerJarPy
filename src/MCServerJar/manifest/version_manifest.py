"""
Minecraft version manifest classes

Author: Quintin Dunn
Date: 12/15/2026
"""

import dataclasses
from datetime import datetime

from src.MCServerJar.manifest.common import VersionType

@dataclasses.dataclass
class VersionManifestEntry:
    id: str
    type: VersionType
    client: object
    release_time: datetime
    sha1: str
    complianceLevel: int

@dataclasses.dataclass
class VersionManifest:
    latest_release: VersionManifestEntry
    latest_snapshot: VersionManifestEntry
    versions: dict[str, VersionManifestEntry]
