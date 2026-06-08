"""Utility functions for the game."""

import os
import json
from config import *


def load_json(filepath):
    """Load JSON file.
    
    Args:
        filepath: Path to JSON file
    
    Returns:
        Parsed JSON data or None if file doesn't exist
    """
    if not os.path.exists(filepath):
        return None
    
    with open(filepath, 'r') as f:
        return json.load(f)


def save_json(filepath, data):
    """Save data to JSON file.
    
    Args:
        filepath: Path to save JSON file
        data: Data to save
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)


def clamp(value, min_val, max_val):
    """Clamp a value between min and max.
    
    Args:
        value: Value to clamp
        min_val: Minimum value
        max_val: Maximum value
    
    Returns:
        Clamped value
    """
    return max(min_val, min(value, max_val))
