from typing import Literal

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
