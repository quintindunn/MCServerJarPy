# MCServerJarPy
MCServerJarPy is a Python library for downloading [Minecraft](https://minecraft.net) server jars.
Vanilla, and many modded jar are supported. For the full list see [Supported Servers](#Supported-servers)

## Installation
MCServerJarPy is only officially [available on PyPi https://pypi.org/project/MCServerJar/](https://pypi.org/project/MCServerJar/).
It can be downloaded using the command:
```
pip install MCServerJar
```

## Example Usage

```py
import os

from MCServerJar import fetch_version_manifest
from MCServerJar.downloaders import VanillaDownloader

if __name__ == '__main__':
    # Get the version manifest
    version_manifest = fetch_version_manifest()
    # Select the client manifest for Minecraft 1.8.9
    client = version_manifest.versions["1.8.9"].get_client()

    # Download the jar to ./output/server.jar
    os.makedirs("./output", exist_ok=True)
    VanillaDownloader.download_server_jar_to(client=client, output_path="./output/server.jar")
```

### Next, see [Version-Manifest](https://github.com/quintindunn/MCServerJarPy/blob/main/docs/Version-Manifest.md)