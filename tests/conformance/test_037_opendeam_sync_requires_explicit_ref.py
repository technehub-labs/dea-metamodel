"""CR-MET-036 — OpenDEAM sync must never silently select a historical model ref."""

from pathlib import Path


BASE = Path(__file__).parent.parent.parent


def test_opendeam_sync_requires_explicit_model_ref():
    workflow = (BASE / ".github" / "workflows" / "opendeam-sync.yml").read_text()

    assert "required: true" in workflow
    assert "github.event.client_payload.model_version || inputs.model_ref" in workflow
    assert 'if [ -z "$REF" ]; then' in workflow
    assert "exit 1" in workflow
    assert "v0.2.0" not in workflow
