"""
Minecraft version manifest classes

Author: Quintin Dunn
Date: 12/15/2026
"""

import dataclasses
from datetime import datetime

from .client_manifest_parser import fetch_client_manifest
from .client_manifest import ClientManifest
from .common import VersionType


@dataclasses.dataclass
class VersionManifestEntry:
    id: str
    type: "VersionType"
    client_url: str
    release_time: "datetime"
    sha1: str
    complianceLevel: int

    def get_client(self) -> "ClientManifest":
        """
        Fetches the client manifest from Mojang's servers.
        :return: Populated ClientManifest object.
        """
        return fetch_client_manifest(self.client_url)


@dataclasses.dataclass
class VersionManifest:
    latest_release: "VersionManifestEntry"
    latest_snapshot: "VersionManifestEntry"
    versions: dict[str, "VersionManifestEntry"]
