import json; from pathlib import Path

class HardwareProject:
    def create(self, name: str) -> dict:
        d = Path.cwd() / name; d.mkdir(parents=True, exist_ok=True)
        for fname, content in {
            "hardware.yaml": f'design:\n  name: "{name}"\n  type: PCB\n  version: "1.0"\n  license: CERN-OHL-S-2.0\ncompliance:\n  open_hardware: true\n  safety: true\n  documentation: true\n',
            "README.md": f"# {name}\n\nOpen hardware design scaffolded with OpenHardwareKit.\n",
        }.items():
            (d / fname).write_text(content)
        compliance_dir = d / ".openhardwarekit"; compliance_dir.mkdir(exist_ok=True)
        (compliance_dir / "compliance.json").write_text(json.dumps({
            "compliance_baked_in": True, "standards": ["OPEN-HARDWARE", "SAFETY", "DOCUMENTATION", "CERN-OHL"], "version": "0.1.0",
        }, indent=2))
        for x in ["designs", "firmware", "docs", "tests"]: (d / x).mkdir(exist_ok=True); (d / x / ".gitkeep").write_text("")
        return {"project": name, "directory": str(d), "compliance": "baked in"}
