"""CR-MET-025: canonical Actor–Role fulfilment and measurement-subject coverage."""
import json
from pathlib import Path

import yaml

BASE = Path(__file__).parent.parent.parent


def test_actor_fulfils_role_with_canonical_direction_and_cardinality(relationships):
    relation = next(r for r in relationships if r["id"] == "dea:fulfills")
    assert relation["name"] == "Fulfils Role"
    assert relation["category"] == "realization"
    assert relation["direction"] == "source-to-target"
    assert relation["source"]["types"] == ["dea:Actor"]
    assert relation["target"]["types"] == ["dea:Role"]
    assert relation["cardinality"] == {"source": "0..*", "target": "1"}
    assert relation["inverse"] == "dea:fulfilled-by"
    assert relation["temporal"] is True
    assert relation["provenance"] == "required"
    assert relation["lifecycle"] == "active"


def test_actor_role_registry_and_instance_schema_agree(relationships):
    registry = yaml.safe_load(
        (BASE / "metamodel" / "registry" / "relationships.yaml").read_text()
    )
    projected = next(r for r in registry["relationships"] if r["id"] == "dea:fulfills")
    assert projected == {
        "id": "dea:fulfills",
        "name": "Fulfils Role",
        "category": "realization",
        "source": ["dea:Actor"],
        "target": ["dea:Role"],
        "inverse": "dea:fulfilled-by",
        "status": "normative",
        "lifecycle": "active",
    }
    schema = json.loads(
        (BASE / "schemas" / "relationships" / "relationship-instance.json").read_text()
    )
    assert "fulfills" in schema["properties"]["relationship_type"]["enum"]


def test_measurement_subject_includes_actor_and_role(relationships):
    relation = next(r for r in relationships if r["id"] == "dea:measures-subject")
    targets = set(relation["target"]["types"])
    assert {"dea:Actor", "dea:Role"} <= targets
    assert relation["source"]["types"] == ["dea:Measurement"]
    assert relation["cardinality"] == {"source": "1", "target": "1"}
    assert relation["inverse"] == "dea:measured-by"


def test_role_requires_skill_semantics_are_preserved(relationships):
    relation = next(r for r in relationships if r["id"] == "dea:requires")
    assert "dea:Role" in relation["source"]["types"]
    assert "dea:Skill" in relation["target"]["types"]
    assert "dea:Actor" not in relation["target"]["types"]


def test_legacy_fulfilled_by_edge_maps_to_canonical_inverse():
    crosswalk = yaml.safe_load(
        (BASE / "metamodel" / "migration" / "relationship-crosswalk.yaml").read_text()
    )
    entry = next(
        e for e in crosswalk["crosswalk"]["viewer_label_mappings"] if e.get("current") == "fulfilled by"
    )
    assert entry["proposed"] == "dea:fulfills"
    assert entry["reverse"] is True
    assert entry["status"] == "accepted"
