"""Test 005 (CR-1.9): viewer graph version equals the source metamodel version."""
import json

from conftest import BASE


def test_viewer_graph_version_equals_metamodel(canonical_version):
    g = json.loads((BASE / "viewer" / "entity-graph.json").read_text())
    assert g.get("metamodel_version") == canonical_version, \
        f"viewer graph {g.get('metamodel_version')} != canonical {canonical_version} " \
        "(regenerate: generate_entity_graph.py)"


def test_readme_open_deam_pin_matches_viewer_graph():
    g = json.loads((BASE / "viewer" / "entity-graph.json").read_text())
    readme = (BASE / "README.md").read_text()
    pin = g.get("opendeam_model_pin")
    assert pin, "viewer graph must declare its OpenDEAM source pin"
    assert f"OpenDEAM-{pin}" in readme, "README OpenDEAM badge is stale"
    assert f"tree/{pin}" in readme, "README OpenDEAM link is stale"
