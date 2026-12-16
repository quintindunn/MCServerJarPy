"""
Minecraft client manifest classes

Useful sources: https://minecraft.wiki/w/Client.json

Author: Quintin Dunn
Date: 12/16/2026
"""

import dataclasses
from datetime import datetime

from .common import VersionType, JavaComponent


@dataclasses.dataclass
class ClientManifest:
    assetIndex: "AssetIndex"
    assets: str
    complianceLevel: int
    downloads: "Downloads"
    id: str
    javaVersion: "JavaVersion"
    mainClass: str
    minecraftArguments: str | None
    minimumLauncherVersion: int
    releaseTime: "datetime"
    time: "datetime"
    type: "VersionType"


# For manifest["assetIndex"]
@dataclasses.dataclass
class AssetIndex:
    id: str
    sha1: str
    size: int
    totalsize: int
    url: str


# For manifest["downloads"]
@dataclasses.dataclass
class Downloads:
    # NOTE: Not all versions support a client, server, and windows_server.
    # Some only support the client, or client and server, but not windows_server, etc.
    client: "Download | None"
    server: "Download | None"  # Exists in version > 1.2.4
    windows_server: "Download | None"  # Exists in versions > 1.2.4 and ≤ 16w04a, except in 14w11b, 14w08a, and 13w16b.


# For manifest["downloads"][k]
@dataclasses.dataclass
class Download:
    sha1: str
    size: int
    url: str


# For manifest["javaVersion"]
@dataclasses.dataclass
class JavaVersion:
    component: JavaComponent
    major_version: int
