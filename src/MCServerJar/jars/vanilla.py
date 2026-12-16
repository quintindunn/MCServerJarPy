"""
Minecraft vanilla jar downloader.

Author: Quintin Dunn
Date: 12/15/2026
"""
from src.MCServerJar.jars.generic import GenericDownloader


class VanillaDownloader(GenericDownloader):
    def __init__(self):
        super().__init__()
