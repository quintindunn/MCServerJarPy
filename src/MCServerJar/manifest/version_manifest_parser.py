"""
Minecraft version manifest parser

Author: Quintin Dunn
Date: 12/15/2026
"""

from datetime import datetime

from MCServerJar.common.requester import Requester
from MCServerJar.manifest.version_manifest import (
    VersionManifestEntry,
    VersionManifest,
)

VERSION_MANIFEST_URL = "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"


def version_manifest_entry_from_json(data: dict) -> "VersionManifestEntry":
    """
    Builds a version manifest entry from JSON data from the version manifest.
    :param data: The data for the entry e.g.
        {
            "id": "1.8.9",
            "type": "release",
            "url": "https://piston-meta.mojang.com/v1/packages/d546f1707a3f2b7d034eece5ea2e311eda875787/1.8.9.json",
            "time": "2021-12-15T15:44:12+00:00",
            "releaseTime": "2015-12-03T09:24:39+00:00",
            "sha1": "d546f1707a3f2b7d034eece5ea2e311eda875787",
            "complianceLevel": 0
        }
    :return: The parsed VersionManifestEntry object.
    """

    assert data["type"] in ("release", "snapshot", "old_beta", "old_alpha")
    return VersionManifestEntry(
        id=data["id"],
        type=data["type"],
        client_url=data["url"],  # TODO: replace with actual client manifest.
        release_time=datetime.fromisoformat(data["releaseTime"]),
        sha1=data["sha1"],
        complianceLevel=data["complianceLevel"],
    )


def version_manifest_from_json(data: dict) -> "VersionManifest":
    """
    Generates the version manifest from the JSON data from the version_manifest_v2 file from Mojang.
    :param data: The JSON data from the version manifest.
    :return: The parsed VersionManifest object.
    """

    versions = {}
    for version in data["versions"]:
        versions[version["id"]] = version_manifest_entry_from_json(version)

    return VersionManifest(
        latest_release=versions[data["latest"]["release"]],
        latest_snapshot=versions[data["latest"]["snapshot"]],
        versions=versions,
    )


def fetch_version_manifest() -> "VersionManifest":
    """
    Requests and parses the version_manifest_v2 file from Mojang.
    :return: The parsed VersionManifest file.
    """
    request = Requester.get(VERSION_MANIFEST_URL)
    request.raise_for_status()
    return version_manifest_from_json(request.json())
