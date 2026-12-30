"""CR-MET-033 — runtime rejects cross-profile Skill endpoint substitution."""

import pytest

from runtime.api.service import RuntimeService, SemanticValidationError
from runtime.graph import InMemoryGraphStore


def test_actor_skill_and_agent_agent_skill_relationships_are_separate():
    store = InMemoryGraphStore()
    service = RuntimeService(store)
    entities = [
        ("dea:actor-test", "Actor"),
        ("dea:skill-test", "Skill"),
        ("dea:agent-test", "Agent"),
        ("dea:agent-skill-test", "AgentSkill"),
        ("dea:role-test", "Role"),
    ]
    for entity_id, entity_type in entities:
        service.create_entity(entity_id, entity_type, entity_type)

    service.create_relationship(
        "dea:actor-test", "possesses-skill", "dea:skill-test",
        provenance={
            "type": "manual",
            "reference": "evidence:actor-skill-review",
            "asserted_by": "architecture-reviewer",
            "asserted_at": "2026-12-30",
        },
    )
    service.create_relationship(
        "dea:agent-test", "has-skill", "dea:agent-skill-test"
    )

    with pytest.raises(SemanticValidationError, match="structured provenance"):
        service.create_relationship(
            "dea:actor-test", "possesses-skill", "dea:skill-test"
        )

    with pytest.raises(SemanticValidationError):
        service.create_relationship(
            "dea:actor-test", "possesses-skill", "dea:agent-skill-test"
        )
    with pytest.raises(SemanticValidationError):
        service.create_relationship(
            "dea:agent-test", "possesses-skill", "dea:skill-test"
        )
    with pytest.raises(SemanticValidationError):
        service.create_relationship(
            "dea:actor-test", "has-skill", "dea:skill-test"
        )

    # Role fulfilment plus a Role requirement does not infer possession.
    service.create_relationship("dea:actor-test", "fulfills", "dea:role-test")
    service.create_relationship("dea:role-test", "requires", "dea:skill-test")
    possessions = store.edges_of("dea:actor-test", direction="out",
                                  rel_type="possesses-skill")
    assert len(possessions) == 1  # Role fulfilment + requirement created no second edge.
