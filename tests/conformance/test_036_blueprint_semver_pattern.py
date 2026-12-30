"""CR-MET-034 — Blueprint version pattern accepts the canonical numeric triplet."""

import json
import re
from pathlib import Path

from jsonschema import Draft7Validator


BASE = Path(__file__).parent.parent.parent


def test_blueprint_version_pattern_matches_peer_entity_contract():
    schema = json.loads(
        (BASE / "schemas" / "entities" / "blueprint.json").read_text()
    )
    pattern = schema["properties"]["version"]["pattern"]

    assert pattern == r"^\d+\.\d+\.\d+$"
    validator = Draft7Validator(schema)

    valid = ("1.2.3", "0.1.0", "10.20.30")
    invalid = ("1.2", "1.2.3.4", "v1.2.3", "1.x.3", "")

    for version in valid:
        instance = {
            "id": "dea:blueprint-test",
            "name": "Test Blueprint",
            "type": "Blueprint",
            "version": version,
            "domain": "business",
            "abstraction_level": "conceptual",
        }
        assert validator.is_valid(instance), f"expected valid version: {version}"

    for version in invalid:
        instance = {
            "id": "dea:blueprint-test",
            "name": "Test Blueprint",
            "type": "Blueprint",
            "version": version,
            "domain": "business",
            "abstraction_level": "conceptual",
        }
        assert not validator.is_valid(instance), f"expected invalid version: {version}"
