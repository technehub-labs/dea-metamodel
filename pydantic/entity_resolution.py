"""EntityResolution  :  generated from schemas/entities/entity-resolution.json.

Do not edit manually  :  regenerate with:
    python3 .github/scripts/generate_pydantic.py
"""

from __future__ import annotations

from typing import Any, Literal, Optional

from pydantic import Field

from entity import Entity, EntityMetadata, RelationshipInstance



class EntityResolution(Entity):
    """Auditable determination matching an external record to canonical entities; matching and merging are distinct."""

    type: Literal['EntityResolution']
    source_system_ref: str
    source_identifier_value: str
    identifier_type: str
    resolution_state: Any
    match_method: str
    match_score: Optional[float] = None
    review_required: bool
    evidence_refs: list[str]
    decision_actor_ref: Optional[str] = None
    decision_at: Optional[str] = None
    recorded_at: str
    rationale: Optional[str] = None
    resolution_history: Optional[list[str]] = None
    selected_entity_ref: Optional[str] = None
    candidate_entity_refs: Optional[list[str]] = None
    lifecycle_status: Optional[Literal['proposed', 'planned', 'active', 'deprecated', 'retired']] = None
