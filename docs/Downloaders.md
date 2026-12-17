# Downloaders

## About
Downloaders are how you can Download specific jars from MCServerJar. All downloaders at a minimum implement the functions from the `GenericDownloader` class.

## GenericDownloader
All details about the attributes of the version manifest are available at [https://minecraft.wiki/w/Version_manifest.json](https://minecraft.wiki/w/Version_manifest.json#JSON_format)
```py
class GenericDownloader(ABC):
    @staticmethod
    @abstractmethod
    def get_server_jar_url(client: "ClientManifest") -> str | None:
        """
        Returns the URL to the server jar for a specific version if it exists.
        :param client: The client manifest for the version requested.
        :return: The URL to the server jar if it exists, else None.
        """

    @staticmethod
    @abstractmethod
    def stream_server_jar(client: "ClientManifest", chunk_size: int) -> Iterable[bytes]:
        """
        Returns an iterable for downloading a server jar in chunks.
        Like requests.get(stream=True) 
        :param client: The client manifest for the version.
        :param chunk_size: The size of chunks to stream.
        :return: An Iterable which yields chunks of byte data of max size `chunk_size`
        """

    @staticmethod
    @abstractmethod
    def download_server_jar_to(
        client: "ClientManifest",
        output_path: Path | str,
        chunk_size: int,
        overwrite: bool,
    ) -> None:
        """
        Downloads a server jar to a specified path using chunking.
        :param client: The client manifest for the version.
        :param output_path: The path to output the server jar to.
        :param chunk_size: The size of chunks to stream.
        :param overwrite: True to overwrite existing files
        :return: None
        """
```

## Why does this matter?
All downloaders are guaranteed to implement at least these methods.

[//]: # (# Next: [Vanilla Downloader]&#40;./Vanilla-Downloader.md&#41;)