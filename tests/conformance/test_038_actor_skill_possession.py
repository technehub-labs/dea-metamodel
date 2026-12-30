"""CR-MET-033 — Actor–Skill possession contract and generated-surface parity."""

import json
from pathlib import Path

import yaml


BASE = Path(__file__).parent.parent.parent


def test_actor_skill_possession_contract_is_consistent():
    model = yaml.safe_load((BASE / "metamodel" / "dea-metamodel.yaml").read_text())
    registry = yaml.safe_load((BASE / "metamodel" / "registry" / "relationships.yaml").read_text())
    relationships = {r["id"]: r for r in model["relationships"]}
    entities = {e["id"]: e for e in model["entities"]}
    assert entities["dea:Skill"]["membership"]["profile"] == "dea:business"
    assert entities["dea:AgentSkill"]["membership"]["profile"] == "dea:agentic"
    projected = {r["id"]: r for r in registry["relationships"]}

    possession = relationships["dea:possesses-skill"]
    assert possession["source"]["types"] == ["dea:Actor"]
    assert possession["target"]["types"] == ["dea:Skill"]
    assert possession["inverse"] == "dea:skill-possessed-by"
    assert possession["category"] == "structural"
    assert possession["temporal"] is True
    assert possession["provenance"] == "required"
    assert possession["lifecycle"] == "active"
    assert projected["dea:possesses-skill"]["source"] == ["dea:Actor"]
    assert projected["dea:possesses-skill"]["target"] == ["dea:Skill"]
    assert projected["dea:possesses-skill"]["inverse"] == "dea:skill-possessed-by"
    assert projected["dea:possesses-skill"]["category"] == "structural"

    agent_skill = relationships["dea:has-skill"]
    assert agent_skill["source"]["types"] == ["dea:Agent"]
    assert agent_skill["target"]["types"] == ["dea:AgentSkill"]
    assert agent_skill["inverse"] == "dea:skill-of"

    assert relationships["dea:fulfills"]["source"]["types"] == ["dea:Actor"]
    assert relationships["dea:fulfills"]["target"]["types"] == ["dea:Role"]
    assert "dea:Skill" in relationships["dea:requires"]["target"]["types"]
    assert "dea:AssessmentCriterion" in relationships["dea:assesses"]["source"]["types"]
    assert "dea:Entity" in relationships["dea:assesses"]["target"]["types"]


def test_possession_is_typed_and_provenance_is_required():
    schema = json.loads(
        (BASE / "schemas" / "relationships" / "relationship-instance.json").read_text()
    )
    assert "possesses-skill" in schema["properties"]["relationship_type"]["enum"]
    rule = next(
        x for x in schema["allOf"]
        if x.get("if", {}).get("properties", {}).get("relationship_type", {}).get("const")
        == "possesses-skill"
    )
    assert set(rule["then"]["properties"]["provenance"]["required"]) == {
        "type", "reference", "asserted_by", "asserted_at"
    }

    sql = (BASE / "sqlite" / "schema.sql").read_text()
    ts = (BASE / "typescript" / "src" / "interfaces.ts").read_text()
    ttl = (BASE / "ttl" / "dea-metamodel-ontology.ttl").read_text()
    docs = (BASE / "specification" / "catalogues" / "relationships.md").read_text()
    assert "'has-skill'" in sql and "'possesses-skill'" in sql
    assert "provenance_json IS NOT NULL" in sql
    assert "'has-skill'" in ts and "'possesses-skill'" in ts
    assert "dea:possessesSkill a owl:ObjectProperty" in ttl
    assert "`dea:possesses-skill`" in docs
