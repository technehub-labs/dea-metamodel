"""ExternalIdentifier  :  generated from schemas/entities/external-identifier.json.

Do not edit manually  :  regenerate with:
    python3 .github/scripts/generate_pydantic.py
"""

from __future__ import annotations

from typing import Any, Literal, Optional

from pydantic import Field

from entity import Entity, EntityMetadata, RelationshipInstance



class ExternalIdentifier(Entity):
    """Source-scoped, temporally bounded assertion linking an external identifier to one canonical OpenDEA Entity."""

    type: Literal["ExternalIdentifier"]
    system_ref: str
    entity_ref: str
    identifier_value: str
    identifier_type: str
    source_record_state: Optional[Any] = None
    valid_time: Any
    """Valid-time interval using the canonical dea:TemporalInterval clock semantics."""
    observed_at: str
    recorded_at: str
    evidence_refs: list[str]
    lifecycle_status: Optional[Literal["proposed", "planned", "active", "deprecated", "retired"]] = None
