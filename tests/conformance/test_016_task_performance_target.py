"""CR-MET-026: Task is a canonical target of dea:performs."""

import json
from pathlib import Path

import yaml

BASE = Path(__file__).parent.parent.parent


def test_performs_includes_task_without_changing_existing_endpoints(relationships):
    relation = next(r for r in relationships if r["id"] == "dea:performs")
    assert relation["direction"] == "source-to-target"
    assert relation["source"]["types"] == [
        "dea:Actor",
        "dea:Orchestrator",
        "dea:OrganizationalUnit",
        "dea:Role",
    ]
    assert relation["target"]["types"] == [
        "dea:Behavior",
        "dea:Orchestration",
        "dea:BusinessFunction",
        "dea:BusinessProcess",
        "dea:Task",
    ]
    assert relation["cardinality"] == {"source": "0..*", "target": "0..*"}
    assert relation["inverse"] == "dea:performed-by"
    assert relation["temporal"] is True
    assert relation["provenance"] == "optional"
    assert relation["status"] == "normative"
    assert relation["lifecycle"] == "active"


def test_performs_registry_includes_task_and_preserves_existing_sources():
    registry = yaml.safe_load(
        (BASE / "metamodel" / "registry" / "relationships.yaml").read_text()
    )
    relation = next(r for r in registry["relationships"] if r["id"] == "dea:performs")
    assert relation["source"] == [
        "dea:Actor",
        "dea:Orchestrator",
        "dea:OrganizationalUnit",
        "dea:Role",
    ]
    assert relation["target"] == [
        "dea:Behavior",
        "dea:Orchestration",
        "dea:BusinessFunction",
        "dea:BusinessProcess",
        "dea:Task",
    ]
    assert relation["inverse"] == "dea:performed-by"


def test_task_entity_uses_canonical_relationship_instances():
    schema = json.loads((BASE / "schemas" / "entities" / "task.json").read_text())
    assert schema["properties"]["relationships"]["items"]["$ref"] == (
        "../relationships/relationship-instance.json"
    )
