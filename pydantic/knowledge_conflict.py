"""KnowledgeConflict  :  generated from schemas/entities/knowledge-conflict.json.

Do not edit manually  :  regenerate with:
    python3 .github/scripts/generate_pydantic.py
"""

from __future__ import annotations

from typing import Any, Literal, Optional

from pydantic import Field

from entity import Entity, EntityMetadata, RelationshipInstance



class KnowledgeConflict(Entity):
    """Preserves contradictory source assertions and their evidence through conflict resolution."""

    type: Literal['KnowledgeConflict']
    subject_entity_ref: str
    property_path: str
    competing_assertions: list[str]
    conflict_state: Any
    resolution_value: Optional[Any] = None
    authority_policy_ref: Optional[str] = None
    decision_actor_ref: Optional[str] = None
    decision_at: Optional[str] = None
    lifecycle_status: Optional[Literal['proposed', 'planned', 'active', 'deprecated', 'retired']] = None
