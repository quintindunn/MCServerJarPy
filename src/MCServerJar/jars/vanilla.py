"""
Minecraft vanilla jar downloader.

Author: Quintin Dunn
Date: 12/15/2026
"""

from typing import Iterable

import requests

from MCServerJar.jars.exceptions import DownloadDoesntExistError
from MCServerJar.manifest.client_manifest import ClientManifest
from src.MCServerJar.jars.generic import GenericDownloader


class VanillaDownloader(GenericDownloader):
    @staticmethod
    def get_server_jar_url(client: "ClientManifest") -> str | None:
        """
        Returns the server jar's url for Mojang's servers if it exists.
        :param client: The ClientManifest for the version.
        :return: The url if it exists, else None
        """
        if client.downloads.server:
            return client.downloads.server.url
        return None

    @staticmethod
    def stream_server_jar(
        client: "ClientManifest", chunk_size: int = 1024 * 1024
    ) -> Iterable[bytes]:
        """
        Yields the contents of the server.jar file from Mojang's servers.
        :param client: The ClientManifest for the version.
        :param chunk_size: The size of chunks that are yielded, default=1MiB.
        :return: Iterable of bytes for the server.
        """
        url = VanillaDownloader.get_server_jar_url(client=client)
        if url is None:
            raise DownloadDoesntExistError(
                f"No server jar found for {client.id}, this commonly happens on versions <= 1.2.4"
            )
        request = requests.get(url=url, stream=True)
        request.raise_for_status()

        for chunk in request.iter_content(chunk_size=chunk_size):
            yield chunk

    @staticmethod
    def get_windows_server_exe_url(client: "ClientManifest") -> str | None:
        """
        Returns the Windows server exe's url for Mojang's servers if it exists.
        :param client: The ClientManifest for the version.
        :return: The url if it exists, else None
        """
        if client.downloads.windows_server:
            return client.downloads.windows_server.url
        return None

    @staticmethod
    def stream_windows_server_exe(
        client: "ClientManifest", chunk_size: int = 1024 * 1024
    ) -> Iterable[bytes]:
        """
        Yields the contents of the windows_server.exe file from Mojang's servers.
        :param client: The ClientManifest for the version.
        :param chunk_size: The size of chunks that are yielded, default=1MiB.
        :return: Iterable of bytes for the server.
        """
        url = VanillaDownloader.get_windows_server_exe_url(client=client)
        if url is None:
            raise DownloadDoesntExistError(
                f"No server exe found for {client.id}, this commonly happens on versions <= 1.2.4"
            )
        request = requests.get(url=url, stream=True)
        request.raise_for_status()

        for chunk in request.iter_content(chunk_size=chunk_size):
            yield chunk
