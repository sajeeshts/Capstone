"""
==========================================================
JSON Utility Module

Provides reusable helper functions for loading and
saving JSON files safely.

Used throughout the project by:

- MCP Servers
- Memory Manager
- Learning Engine
- Evaluation
- Recommendation Engine

==========================================================
"""

import json
import os
import threading
from typing import Any

# ---------------------------------------------------------
# Thread Lock
# ---------------------------------------------------------
# Prevents concurrent write corruption when multiple
# components attempt to update the same JSON file.
# ---------------------------------------------------------

_json_lock = threading.Lock()


# ---------------------------------------------------------
# Ensure Directory Exists
# ---------------------------------------------------------

def ensure_directory_exists(file_path: str) -> None:
    """
    Create parent directory if it does not exist.
    """

    directory = os.path.dirname(file_path)

    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)


# ---------------------------------------------------------
# Load JSON
# ---------------------------------------------------------

def load_json(file_path: str, default_data: Any) -> Any:
    """
    Load JSON file.

    If file does not exist,
    create it with default_data.

    Parameters
    ----------
    file_path : str

    default_data : Any

    Returns
    -------
    Any
    """

    ensure_directory_exists(file_path)

    if not os.path.exists(file_path):

        save_json(
            file_path,
            default_data
        )

        return default_data

    try:

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    except json.JSONDecodeError:

        print(
            f"Invalid JSON detected in {file_path}."
        )

        save_json(
            file_path,
            default_data
        )

        return default_data


# ---------------------------------------------------------
# Save JSON
# ---------------------------------------------------------

def save_json(file_path: str, data: Any) -> None:
    """
    Save JSON safely.

    Parameters
    ----------
    file_path : str

    data : Any
    """

    ensure_directory_exists(file_path)

    with _json_lock:

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )


# ---------------------------------------------------------
# Append JSON List
# ---------------------------------------------------------

def append_json_list(
    file_path: str,
    item: dict
) -> None:
    """
    Append an item to a JSON list.

    Creates the file automatically if required.
    """

    data = load_json(
        file_path,
        []
    )

    data.append(item)

    save_json(
        file_path,
        data
    )


# ---------------------------------------------------------
# Pretty Print JSON
# ---------------------------------------------------------

def pretty_print(data: Any) -> None:
    """
    Print JSON in readable format.
    """

    print(
        json.dumps(
            data,
            indent=4,
            ensure_ascii=False
        )
    )


# ---------------------------------------------------------
# Check File Exists
# ---------------------------------------------------------

def file_exists(file_path: str) -> bool:
    """
    Returns True if file exists.
    """

    return os.path.exists(file_path)


# ---------------------------------------------------------
# Delete JSON File
# ---------------------------------------------------------

def delete_file(file_path: str) -> None:
    """
    Delete file if present.
    """

    if os.path.exists(file_path):

        os.remove(file_path)


# ---------------------------------------------------------
# Reset JSON File
# ---------------------------------------------------------

def reset_json(
    file_path: str,
    default_data: Any
) -> None:
    """
    Reset JSON file to default structure.
    """

    save_json(
        file_path,
        default_data
    )
