"""
Minecraft server jar downloaders.

Author: Quintin Dunn
Date: 12/15/2026
"""

from MCServerJar.downloaders.vanilla import VanillaDownloader

DOWNLOADERS = {
    "vanilla": VanillaDownloader
}