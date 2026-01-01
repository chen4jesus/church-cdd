import json
import os
from pathlib import Path
from typing import Type, TypeVar, Any
from pydantic import BaseModel
from . import schemas

# Get the data directory path
DATA_DIR = Path(__file__).parent.parent / "data"

T = TypeVar('T', bound=BaseModel)

def load_json_data(filename: str):
    """Load data from a JSON file in the data directory."""
    file_path = DATA_DIR / filename
    if not file_path.exists():
        return {}

    with open(file_path, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def load_and_validate(filename: str, model: Type[T]) -> dict:
    """Load data and validate it against a Pydantic model."""
    data = load_json_data(filename)
    if not data:
        # If no data, we might return an empty dict or a default model if allowed
        # For now, return empty dict to avoid breaking existing logic in templates
        return {}
    
    try:
        validated_data = model.model_validate(data)
        return validated_data.model_dump()
    except Exception as e:
        print(f"Error validating {filename}: {e}")
        # Return raw data or empty dict? 
        # For a strict contract, we should probably handle this better, 
        # but for now let's return empty to show there's an issue.
        return {}

def get_church_info():
    """Get church basic information."""
    return load_and_validate("church_info.json", schemas.ChurchInfo)

def get_history():
    """Get church history."""
    return load_and_validate("history.json", schemas.History)

def get_fellowships():
    """Get fellowship groups information."""
    return load_and_validate("fellowships.json", schemas.Fellowships)

def get_ministries():
    """Get ministries and events information."""
    return load_and_validate("ministries.json", schemas.Ministries)

def get_sermons():
    """Get sermons information."""
    return load_and_validate("sermons.json", schemas.Sermons)
