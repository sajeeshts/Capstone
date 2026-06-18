"""
==========================================================
MCP Models

Shared request/response models.

==========================================================
"""

from dataclasses import dataclass
from typing import Any


@dataclass
class MCPRequest:

    service: str

    action: str

    payload: dict


@dataclass
class MCPResponse:

    success: bool

    data: Any

    message: str = ""
