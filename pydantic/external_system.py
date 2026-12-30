"""ExternalSystem  :  generated from schemas/entities/external-system.json.

Do not edit manually  :  regenerate with:
    python3 .github/scripts/generate_pydantic.py
"""

from __future__ import annotations

from typing import Any, Literal, Optional

from pydantic import Field

from entity import Entity, EntityMetadata, RelationshipInstance



class ExternalSystem(Entity):
    """An independently identifiable external information system or authoritative source; distinct from EvidenceSource."""

    type: Literal["ExternalSystem"]
    system_type: str
    provider: str
    product_or_service_version: Optional[str] = None
    endpoint_reference: Optional[str] = None
    """Locator only; never a credential."""
    authentication_reference: Optional[str] = None
    """Secret-store reference only; never a credential or secret."""
    classification: str
    accountable_owner: str
    declared_capabilities: Optional[list[str]] = None
    lifecycle_status: Literal["proposed", "planned", "active", "deprecated", "retired"]
