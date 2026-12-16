"""
Interface for downloaders.

Author: Quintin Dunn
Date: 12/15/2026
"""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Iterable

from MCServerJar.manifest.client_manifest import ClientManifest


class GenericDownloader(ABC):
    @staticmethod
    @abstractmethod
    def get_server_jar_url(client: "ClientManifest") -> str | None:
        pass

    @staticmethod
    @abstractmethod
    def stream_server_jar(client: "ClientManifest", chunk_size: int) -> Iterable[bytes]:
        pass

    @staticmethod
    @abstractmethod
    def download_server_jar_to(
        client: "ClientManifest",
        output_path: Path | str,
        chunk_size: int,
        overwrite: bool,
    ):
        pass
