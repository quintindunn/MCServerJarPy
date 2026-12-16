"""
Minecraft client manifest parser

Author: Quintin Dunn
Date: 12/16/2026
"""
from datetime import datetime

import requests

from src.MCServerJar.manifest.client_manifest import ClientManifest, AssetIndex, Downloads, Download, JavaVersion
from src.MCServerJar.manifest.common import JAVA_COMPONENTS


def asset_index_from_json(data: dict) -> AssetIndex:
    """
    Parses the asset index from the client.json file.
    :param data: The JSON data from client.json["assetIndex"]
    :return: The parsed AssetIndex object.
    """

    return AssetIndex(
        id=data["id"],
        sha1=data["sha1"],
        size=data["size"],
        totalsize=data["totalSize"],
        url=data["url"]
    )

def download_from_json(data: dict) -> Download | None:
    """
    Parses an individual download from JSON data from client.json["downloads"]["k"]
    :param data: The data from client.json["downloads"]["k"]
    :return: The populated Download object if one exists, else None.
    """

    if not data:
        return None

    return Download(
        sha1=data["sha1"],
        size=data["size"],
        url=data["url"]
    )

def downloads_from_json(data: dict) -> Downloads:
    """
    Parses the client.json["downloads"] section into a Downloads object.
    :param data: The JSON data from client.json["downloads"]
    :return: The populated Downloads object.
    """

    return Downloads(
        client=download_from_json(data.get("client", {})),
        server=download_from_json(data.get("server", {})),
        windows_server=download_from_json(data.get("windows_server", {}))
    )

def java_version_from_json(data: dict) -> JavaVersion:
    """
    Parses the Java version from the client.json.
    :param data: The JSON data from client.json["javaVersion"]
    :return: The populated JavaVersion object if the version > 13w38c, otherwise a default JavaVersion object.
    """

    if not data:
        # Versions 13w38c and before do not have the javaVersion defined
        return JavaVersion(
            component="undefined",
            major_version=8
        )

    if data["component"] not in JAVA_COMPONENTS:
        print(data["component"])
    assert data["component"] in JAVA_COMPONENTS
    return JavaVersion(
        component=data["component"],
        major_version=data["majorVersion"]
    )

def client_manifest_from_json(data: dict) -> ClientManifest:
    """
    Parses the client.json file into a ClientManifest object.
    :param data: The JSON data from https://piston-meta.mojang.com/v1/packages/<CLIENT_JSON_HASH>/<ID>.json
    (for example: https://piston-meta.mojang.com/v1/packages/f8472901afe69ddbe599112d9fc656d3adcd1d5c/15w49b.json)
    :return: The populated Downloads object.
    """

    print(data)
    return ClientManifest(
        assetIndex=asset_index_from_json(data["assetIndex"]),
        assets=data["assets"],
        complianceLevel=data.get("complianceLevel", 0),
        downloads=downloads_from_json(data["downloads"]),
        id=data["id"],
        javaVersion=java_version_from_json(data.get("javaVersion", {})),
        mainClass=data["mainClass"],
        minecraftArguments=data.get("minecraftArguments", None),
        minimumLauncherVersion=data["minimumLauncherVersion"],
        releaseTime=datetime.fromisoformat(data["releaseTime"]),
        time=datetime.fromisoformat(data["time"]),
        type=data["type"]
    )

def fetch_client_manifest(url: str) -> ClientManifest:
    """
    Requests and parses the client.json file from Mojang.
    :return: The parsed ClientManifest.
    """
    request = requests.get(url)
    request.raise_for_status()
    return client_manifest_from_json(request.json())
