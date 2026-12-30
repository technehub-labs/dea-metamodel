"""CR-MET-033 — runtime rejects cross-profile Skill endpoint substitution."""

import pytest

from runtime.api.service import RuntimeService, SemanticValidationError
from runtime.graph import InMemoryGraphStore


def test_actor_skill_and_agent_agent_skill_relationships_are_separate():
    store = InMemoryGraphStore()
    service = RuntimeService(store)
    entities = [
        ("actor.test", "Actor"),
        ("skill.test", "Skill"),
        ("agent.test", "Agent"),
        ("agent-skill.test", "AgentSkill"),
        ("role.test", "Role"),
        ("criterion.test", "AssessmentCriterion"),
    ]
    for entity_id, entity_type in entities:
        service.create_entity(entity_id, entity_type, entity_type)

    service.create_relationship(
        "actor.test", "possesses-skill", "skill.test",
        provenance={
            "type": "manual",
            "reference": "evidence:actor-skill-review",
            "asserted_by": "architecture-reviewer",
            "asserted_at": "2026-12-30",
        },
    )
    service.create_relationship(
        "agent.test", "has-skill", "agent-skill.test"
    )

    with pytest.raises(SemanticValidationError, match="structured provenance"):
        service.create_relationship(
            "actor.test", "possesses-skill", "skill.test"
        )

    with pytest.raises(SemanticValidationError):
        service.create_relationship(
            "actor.test", "possesses-skill", "agent-skill.test"
        )
    with pytest.raises(SemanticValidationError):
        service.create_relationship(
            "agent.test", "possesses-skill", "skill.test"
        )
    with pytest.raises(SemanticValidationError):
        service.create_relationship(
            "actor.test", "has-skill", "skill.test"
        )

    # Role fulfilment plus a Role requirement does not infer possession.
    service.create_relationship("actor.test", "fulfills", "role.test")
    service.create_relationship("role.test", "requires", "skill.test")
    service.create_relationship("criterion.test", "assesses", "skill.test")
    possessions = store.edges_of("actor.test", direction="out",
                                  rel_type="possesses-skill")
    assert len(possessions) == 1  # Role fulfilment + requirement created no second edge.
