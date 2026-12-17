"""
Minecraft server jar downloaders.

Author: Quintin Dunn
Date: 12/15/2026
"""
from typing import Literal, Type

from MCServerJar.downloaders.VanillaDownloader import VanillaDownloader
from MCServerJar.downloaders.SpigotDownloader import SpigotDownloader
from MCServerJar.downloaders.CraftBukkitDownloader import CraftBukkitDownloader
from MCServerJar.downloaders.generic import GenericDownloader as _GenericDownloader

DOWNLOADER_TYPES = Literal["vanilla", "spigot", "craftbukkit"]

DOWNLOADERS: dict[DOWNLOADER_TYPES, Type[_GenericDownloader]] = {
    "vanilla": VanillaDownloader,
    "spigot": SpigotDownloader,
    "craftbukkit": CraftBukkitDownloader
}