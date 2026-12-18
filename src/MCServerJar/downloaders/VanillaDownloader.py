"""
Minecraft vanilla jar downloader.

Author: Quintin Dunn
Date: 12/15/2026
"""

import hashlib
from pathlib import Path
from typing import Iterable, Literal

from MCServerJar.common.requester import Requester
from MCServerJar.exceptions.exceptions import DownloadDoesntExistError, HashMismatchError
from MCServerJar.manifest.client_manifest import ClientManifest
from MCServerJar.downloaders.generic import GenericDownloader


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
        with Requester.get(url=url, stream=True) as response:
            response.raise_for_status()
            for chunk in response.iter_content(chunk_size=chunk_size):
                yield chunk

    @staticmethod
    def _download_jar_to(
        source: Literal["server", "windows_server"],
        client: "ClientManifest",
        output_path: Path | str,
        chunk_size: int = 1024 * 1024,
        overwrite: bool = False,
        check_hash: bool = True,
    ) -> None:
        """
        Downloads the specified file to a path.
        :param client: The ClientManifest for the version.
        :param output_path: The output path of the download.
        :param chunk_size: The size of chunks that are yielded, default=1MiB.
        :param overwrite: Whether to overwrite pre-existing files.
        :param check_hash: Whether to check the hash of the downloaded file.
        :return: None
        """

        source_obj = (
            client.downloads.server
            if source == "server"
            else client.downloads.windows_server
        )

        if not source_obj:
            raise DownloadDoesntExistError(
                f"No server jar found for {client.id}, this commonly happens on versions <= 1.2.4"
            )
        if isinstance(output_path, str):
            output_path = Path(output_path)

        if not overwrite and output_path.exists():
            raise FileExistsError(f"{output_path.absolute()} already exists!")

        with output_path.open(mode="wb") as f:
            fn = (
                VanillaDownloader.stream_server_jar
                if source == "server"
                else VanillaDownloader.stream_windows_server_exe
            )
            for chunk in fn(client=client, chunk_size=chunk_size):
                f.write(chunk)

        if check_hash:
            with output_path.open("rb") as f:
                digest = hashlib.file_digest(f, "sha1").hexdigest()

            if digest != source_obj.sha1:
                raise HashMismatchError(
                    f"Downloaded hash doesn't match expected! ({digest!r} != {source_obj.sha1!r})"
                )

    @staticmethod
    def download_server_jar_to(
        client: "ClientManifest",
        output_path: Path | str,
        chunk_size: int = 1024 * 1024,
        overwrite: bool = False,
        check_hash: bool = True,
    ) -> None:
        """
        Downloads the server.jar file to a path.
        :param client: The ClientManifest for the version.
        :param output_path: The output path of the download.
        :param chunk_size: The size of chunks that are yielded, default=1MiB.
        :param overwrite: Whether to overwrite pre-existing files.
        :param check_hash: Whether to check the hash of the downloaded file.
        :return: None
        """
        VanillaDownloader._download_jar_to(
            source="server",
            client=client,
            output_path=output_path,
            chunk_size=chunk_size,
            overwrite=overwrite,
            check_hash=check_hash,
        )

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

        with Requester.get(url=url, stream=True) as response:
            response.raise_for_status()
            for chunk in response.iter_content(chunk_size=chunk_size):
                yield chunk

    @staticmethod
    def download_windows_server_exe(
        client: "ClientManifest",
        output_path: Path | str,
        chunk_size: int = 1024 * 1024,
        overwrite: bool = False,
        check_hash: bool = True,
    ) -> None:
        """
        Downloads the server.exe file to a path.
        :param client: The ClientManifest for the version.
        :param output_path: The output path of the download.
        :param chunk_size: The size of chunks that are yielded, default=1MiB.
        :param overwrite: Whether to overwrite pre-existing files.
        :param check_hash: Whether to check the hash of the downloaded file.
        :return: None
        """
        VanillaDownloader._download_jar_to(
            source="windows_server",
            client=client,
            output_path=output_path,
            chunk_size=chunk_size,
            overwrite=overwrite,
            check_hash=check_hash,
        )
