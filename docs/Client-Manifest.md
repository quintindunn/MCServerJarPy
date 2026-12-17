# Client Manifest (client.json)

## About
The Client manifest / Version JSON files holds information regarding how a version is downloaded and launched. For the Purposes of MCServerJar, only the Downloads section, and Java section matters.

Source: [Minecraft.wiki](https://minecraft.wiki/w/Client.json)

## Client Manifest
All details about the attributes of the client manifest are available at [https://minecraft.wiki/w/Client.json](https://minecraft.wiki/w/Client.json#JSON_format)
```py
VERSION_TYPES = ("release", "snapshot", "old_beta", "old_alpha")
JAVA_COMPONENTS = (
    "undefined",
    "jre-legacy",
    "java-runtime-alpha",
    "java-runtime-beta",
    "java-runtime-gamma",
    "java-runtime-gamma-snapshot",
    "java-runtime-delta",
    "java-runtime-epsilon",
)

VersionType = Literal["release", "snapshot", "old_beta", "old_alpha"]
JavaComponent = Literal[
    "undefined",
    "jre-legacy",
    "java-runtime-alpha",
    "java-runtime-beta",
    "java-runtime-gamma",
    "java-runtime-gamma-snapshot",
    "java-runtime-delta",
    "java-runtime-epsilon",
]

class ClientManifest:
    assetIndex: "AssetIndex"
    assets: str
    complianceLevel: int
    downloads: "Downloads"
    id: str
    javaVersion: "JavaVersion"
    mainClass: str
    minecraftArguments: str | None
    minimumLauncherVersion: int
    releaseTime: "datetime"
    time: "datetime"
    type: "VersionType"

class AssetIndex:
    id: str
    sha1: str
    size: int
    totalsize: int
    url: str

class Downloads:
    # NOTE: Not all versions support a client, server, and windows_server.
    # Some only support the client, or client and server, but not windows_server, etc.
    client: "Download | None"
    server: "Download | None"  # Exists in version > 1.2.4
    windows_server: "Download | None"  # Exists in versions > 1.2.4 and ≤ 16w04a, except in 14w11b, 14w08a, and 13w16b.

class Download:
    sha1: str
    size: int
    url: str

class JavaVersion:
    component: JavaComponent
    major_version: int
```

## Why does this matter?
The `ClientManifest` is used as the context passed into different [Downloaders](https://github.com/quintindunn/MCServerJarPy/blob/main/docs/Downloaders.md) for downloading information regarding a specific version.

# Next: [Downloaders](https://github.com/quintindunn/MCServerJarPy/blob/main/docs/Downloaders.md)

