from pathlib import Path; import json, pytest

@pytest.fixture
def hw_project(tmp_path):
    p = tmp_path / "my-hw"; p.mkdir()
    (p / "README.md").write_text("# Hardware\n")
    (p / "LICENSE").write_text("CERN-OHL-S-2.0")
    (p / "SECURITY.md").write_text("# Security\n")
    (p / "GOVERNANCE.md").write_text("# Governance\n")
    (p / "hardware.yaml").write_text("design:\n  name: test\n")
    (p / "design.kicad_pcb").write_text("PCB\n")
    (p / ".openhardwarekit").mkdir(); (p / ".openhardwarekit" / "compliance.json").write_text(json.dumps({"ok": True}))
    return p

@pytest.fixture
def empty_hw(tmp_path):
    p = tmp_path / "empty"; p.mkdir(); return p
