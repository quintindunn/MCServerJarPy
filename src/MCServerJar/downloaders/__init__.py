"""
Minecraft server jar downloaders.

Author: Quintin Dunn
Date: 12/15/2026
"""

from MCServerJar.downloaders.VanillaDownloader import VanillaDownloader
from MCServerJar.downloaders.SpigotDownloader import SpigotDownloader

DOWNLOADERS = {
    "vanilla": VanillaDownloader,
    "spigot": SpigotDownloader
}