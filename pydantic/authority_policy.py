"""AuthorityPolicy  :  generated from schemas/entities/authority-policy.json.

Do not edit manually  :  regenerate with:
    python3 .github/scripts/generate_pydantic.py
"""

from __future__ import annotations

from typing import Any, Literal, Optional

from pydantic import Field

from entity import Entity, EntityMetadata, RelationshipInstance



class AuthorityPolicy(Entity):
    """Governance Policy specialization assigning source authority by property and scope over an effective interval."""

    type: Literal['AuthorityPolicy']
    policy_ref: Optional[str] = None
    """The specialized canonical dea:Policy identity."""
    scope: dict[str, Any]
    assignments: list[str]
    tie_breaker: Any
    accountable_owner: str
    approval_reference: str
    lifecycle_status: Optional[Any] = None
