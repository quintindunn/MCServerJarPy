# Version Manifest

## About
> **version_manifest.json** and its variant **version_manifest_v2.json** are files containing a list of Java Edition versions from [piston-meta.mojang.com](piston-meta.mojang.com). 

Source: [Minecraft.wiki](https://minecraft.wiki/w/Version_manifest.json)

## Version Manifest
All details about the attributes of the version manifest are available at [https://minecraft.wiki/w/Version_manifest.json](https://minecraft.wiki/w/Version_manifest.json#JSON_format)
```py
VERSION_ID = str

class VersionManifestEntry:
    id: str
    type: "VersionType"
    client_url: str
    release_time: "datetime"
    sha1: str
    complianceLevel: int

    def get_client(self) -> "ClientManifest":
        """
        Fetches the client manifest from Mojang's servers.
        :return: Populated ClientManifest object.
        """
        ...

class VersionManifest:
    latest_release: "VersionManifestEntry"
    latest_snapshot: "VersionManifestEntry"
    versions: dict[VERSION_ID, "VersionManifestEntry"]
```

## Why does this matter?
The `VersionManifest` is how you'll find the [Client Manifest](https://github.com/quintindunn/MCServerJarPy/blob/main/docs/Client-Manifest.md) for whatever Minecraft version you want.

# Next: [Client Manifest](https://github.com/quintindunn/MCServerJarPy/blob/main/docs/Client-Manifest.md)