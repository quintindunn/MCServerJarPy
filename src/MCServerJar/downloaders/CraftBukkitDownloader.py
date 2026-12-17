"""
Minecraft CraftBukkit jar downloader.

Author: Quintin Dunn
Date: 12/17/2026
"""

from pathlib import Path
from typing import Iterable

from MCServerJar.downloaders.generic import GetBukkitDownloader
from MCServerJar.manifest.client_manifest import ClientManifest

from MCServerJar.util import get_bukkit_download_to as _get_bukkit_download_to
from MCServerJar.util import get_bukkit_stream as _get_bukkit_stream
from MCServerJar.util import get_bukkit_get_url as _get_bukkit_get_url


class CraftBukkitDownloader(GetBukkitDownloader):
    @staticmethod
    def get_server_jar_url(client: "ClientManifest") -> str | None:
        """
        Returns the URL to the craft bukkit jar for a specific version if it exists.
        :param client: The client manifest for the version requested.
        :return: The URL to the server jar if it exists, else None.
        """

        return _get_bukkit_get_url(client=client, server_type="craftbukkit")

    @staticmethod
    def stream_server_jar(client: "ClientManifest", chunk_size: int) -> Iterable[bytes]:
        """
        Returns an iterable for downloading the craft bukkit jar in chunks.
        Like requests.get(stream=True)
        :param client: The client manifest for the version.
        :param chunk_size: The size of chunks to stream.
        :return: An Iterable which yields chunks of byte data of max size `chunk_size`
        """

        for chunk in _get_bukkit_stream(client=client, server_type="craftbukkit", chunk_size=chunk_size):
            yield chunk

    @staticmethod
    def download_server_jar_to(
        client: "ClientManifest",
        output_path: Path | str,
        chunk_size: int = 1024*1024,
        overwrite: bool = False,
        check_hash: bool = True,
    ) -> None:
        """
        Downloads the craft bukkit jar to a specified path using chunking.
        :param client: The client manifest for the version.
        :param output_path: The path to output the craft bukkit jar to.
        :param chunk_size: The size of chunks to stream.
        :param overwrite: True to overwrite existing files.
        :param check_hash: Whether to check the hash of the downloaded file.
        :return: None
        """

        _get_bukkit_download_to(client=client, server_type="craftbukkit", output_path=output_path, chunk_size=chunk_size, overwrite=overwrite, check_hash=check_hash)
