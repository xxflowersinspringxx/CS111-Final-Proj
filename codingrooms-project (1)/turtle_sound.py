import os
import sys
from pathlib import Path


# Hide pygame greeting BEFORE import
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
# Hide warnings
import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)

import pygame

# Use the SAME turtle module as main.py
turtle = sys.modules.get("turtle")
if turtle is None:
    import turtle

# Initialize mixer
pygame.mixer.init()

# Store loaded sounds
_sounds = {}

def _load_sound(filename):
    path = Path(filename)

    if filename not in _sounds:
        if not path.exists():
            raise FileNotFoundError(filename)

        _sounds[filename] = pygame.mixer.Sound(str(path))


def register_sound(self, filename):
    """Register a sound file."""
    _load_sound(filename)


def play_sound(self, filename):
    """Play a sound."""
    _load_sound(filename)
    _sounds[filename].play()


def loop_sound(self, filename):
    """Play a sound forever."""
    _load_sound(filename)
    _sounds[filename].play(loops=-1)


def stop_sound(self, filename):
    """Stop a sound."""
    if filename in _sounds:
        _sounds[filename].stop()


def stop_all_sounds(self):
    pygame.mixer.stop()


# Patch the actual screen class
turtle._Screen.register_sound = register_sound
turtle._Screen.play_sound = play_sound
turtle._Screen.loop_sound = loop_sound
turtle._Screen.stop_sound = stop_sound
turtle._Screen.stop_all_sounds = stop_all_sounds