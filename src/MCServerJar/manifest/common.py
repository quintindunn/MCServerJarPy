from typing import Literal

VERSION_TYPES = ("release", "snapshot", "old_beta", "old_alpha")
JAVA_COMPONENTS = ("jre-legacy", "java-runtime-alpha", "java-runtime-beta", "java-runtime-gamme", "java-runtime-delta", "java-runtime-epsilon")

VersionType = Literal["release", "snapshot", "old_beta", "old_alpha"]
JavaComponent = Literal["jre-legacy", "java-runtime-alpha", "java-runtime-beta", "java-runtime-gamme", "java-runtime-delta", "java-runtime-epsilon"]
