"""
GetBukkit functions for MCServerPy
https://getbukkit.org/about

Author: Quintin Dunn
Date: 12/17/26
"""

import dataclasses
import functools
import hashlib
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Literal, Any

from MCServerJar.common.requester import Requester
from MCServerJar.exceptions.exceptions import DownloadDoesntExistError, HashMismatchError
from MCServerJar.manifest.client_manifest import ClientManifest

GET_BUKKIT_ROOT = "https://getbukkit.org"
SERVER_TYPES = ("spigot", "craftbukkit")
GET_BUKKIT_TYPES = Literal["spigot", "craftbukkit"]


@dataclasses.dataclass
class GetBukkitJar:
    """
    Contains the information for a server jar from GetBukkit.
    """

    type: GET_BUKKIT_TYPES
    version: str
    filename: str
    size: int
    builtAt: datetime
    sha256: str
    downloadUrl: str


@functools.lru_cache(maxsize=1)
def get_bukkit_context():
    """
    Gets and caches the server jars available on GetBukkit.
    :return: A dictionary of GetBukkitJar objects indexed by server type and version.
    """
    jars_context_request = Requester.get(f"{GET_BUKKIT_ROOT}/api/jars")
    jars_context_request.raise_for_status()

    data = jars_context_request.json()

    jars = defaultdict(dict)
    for server_type in SERVER_TYPES:
        for jar in data.get(server_type, []):
            jars[server_type][jar["version"]] = GetBukkitJar(
                type=jar["type"],
                version=jar["version"],
                filename=jar["fileName"],
                size=jar["size"],
                builtAt=datetime.fromisoformat(jar["builtAt"]),
                sha256=jar["sha256"],
                downloadUrl=f"{GET_BUKKIT_ROOT}{jar["downloadUrl"]}"
            )

    return dict(jars)


def select_get_bukkit_obj_attr(
    client: "ClientManifest",
    server_type: GET_BUKKIT_TYPES,
    attr_name: str,
) -> "Any | None":
    """
    Returns the specified attribute of a GetBukkitJar object if it exists.
    :param client: The ClientManifest for the version.
    :param server_type: The type of server to get the attribute for.
    :param attr_name: The name of the attribute to get.
    :return: The attribute if the jar and attribute exist, else None.
    """
    ctx = get_bukkit_context().get(server_type, {}).get(client.id, None)
    if ctx is None:
        return None
    assert isinstance(ctx, GetBukkitJar)
    if not hasattr(ctx, attr_name):
        return None
    return getattr(ctx, attr_name)


# https://getbukkit.org/about
def get_bukkit_get_url(
    client: "ClientManifest", server_type: GET_BUKKIT_TYPES
) -> str | None:
    """
    Returns the server jar's url from GetBukkit if it exists.
    :param client: The ClientManifest for the version.
    :param server_type: The type of server to get the url for.
    :return: The url if it exists, else None.
    """
    return select_get_bukkit_obj_attr(
        client=client, server_type=server_type, attr_name="downloadUrl"
    )


def get_bukkit_get_hash(
    client: "ClientManifest", server_type: GET_BUKKIT_TYPES
) -> str | None:
    """
    Returns the server jar's SHA256 hash from GetBukkit if it exists.
    :param client: The ClientManifest for the version.
    :param server_type: The type of server to get the hash for.
    :return: The SHA256 hash if it exists, else None.
    """
    return select_get_bukkit_obj_attr(
        client=client, server_type=server_type, attr_name="sha256"
    )


def get_bukkit_stream(
    client: "ClientManifest",
    server_type: GET_BUKKIT_TYPES,
    chunk_size: int = 1024 * 1024,
):
    """
    Yields the contents of the server.jar file from GetBukkit.
    :param client: The ClientManifest for the version.
    :param server_type: The type of server to download.
    :param chunk_size: The size of chunks that are yielded, default=1MiB.
    :return: Iterable of bytes for the server.
    """
    url = get_bukkit_get_url(client=client, server_type=server_type)
    if url is None:
        raise DownloadDoesntExistError(f"No server jar found for {client.id}")

    with Requester.get(url, stream=True) as response:
        response.raise_for_status()
        for chunk in response.iter_content(chunk_size=chunk_size):
            yield chunk


def get_bukkit_download_to(
    client: "ClientManifest",
    server_type: GET_BUKKIT_TYPES,
    output_path: Path | str,
    chunk_size: int = 1024 * 1024,
    overwrite: bool = False,
    check_hash: bool = True,
):
    """
    Downloads the server.jar file from GetBukkit to a path.
    :param client: The ClientManifest for the version.
    :param server_type: The type of server to download.
    :param output_path: The output path of the download.
    :param chunk_size: The size of chunks that are yielded, default=1MiB.
    :param overwrite: Whether to overwrite pre-existing files.
    :param check_hash: Whether to check the hash of the downloaded file.
    :return: None
    """
    if isinstance(output_path, str):
        output_path = Path(output_path)

    if not overwrite and output_path.exists():
        raise FileExistsError(f"{output_path.absolute()} already exists!")

    with output_path.open(mode="wb") as f:
        for chunk in get_bukkit_stream(
            client=client, server_type=server_type, chunk_size=chunk_size
        ):
            f.write(chunk)

    if check_hash:
        with output_path.open("rb") as f:
            digest = hashlib.file_digest(f, "sha256").hexdigest()

        expected_sha256 = get_bukkit_get_hash(
            client=client, server_type=server_type
        )
        if digest != expected_sha256:
            raise HashMismatchError(
                f"Downloaded hash doesn't match expected! ({digest!r} != {expected_sha256!r})"
            )


if __name__ == "__main__":
    class f:
        id = "1.8.8"

    get_bukkit_download_to(
        f, "spigot", output_path="./server.jar", overwrite=True, check_hash=True
    )