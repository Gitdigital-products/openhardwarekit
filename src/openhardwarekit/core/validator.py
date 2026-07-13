from pathlib import Path

class HardwareValidator:
    def validate(self, path: Path) -> dict:
        checks = []
        has_config = any(f.name in ("hardware.yaml", "hardware.yml", "hardware.json") for f in path.iterdir() if f.is_file())
        checks.append({"name": "Hardware config", "passed": has_config, "detail": "Config found" if has_config else "No hardware config"})
        has_readme = any(f.name.startswith("README") for f in path.iterdir() if f.is_file())
        checks.append({"name": "Documentation", "passed": has_readme, "detail": "README found" if has_readme else "No README"})
        has_license = any(f.name.startswith("LICENSE") for f in path.iterdir() if f.is_file())
        checks.append({"name": "License", "passed": has_license, "detail": "License found" if has_license else "No license"})
        has_compliance = (path / ".openhardwarekit" / "compliance.json").exists()
        checks.append({"name": "Compliance config", "passed": has_compliance, "detail": "Compliance config found" if has_compliance else "No compliance config"})
        has_designs = any(f.suffix in (".kicad_pcb", ".brd", ".sch", ".gbr") for f in path.rglob("*") if f.is_file())
        checks.append({"name": "Design files", "passed": has_designs, "detail": "Design files found" if has_designs else "No design files (expected .kicad_pcb, .brd, .sch)"})
        has_firmware = any(f.suffix in (".ino", ".c", ".h", ".cpp") for f in path.rglob("*") if f.is_file())
        checks.append({"name": "Firmware", "passed": has_firmware, "detail": "Firmware found" if has_firmware else "No firmware (optional)"})
        has_bom = any(f.name.lower() in ("bom.csv", "bom.yaml", "bom.json", "bill_of_materials.csv") for f in path.rglob("*") if f.is_file())
        checks.append({"name": "Bill of materials", "passed": has_bom, "detail": "BOM found" if has_bom else "No BOM"})
        return {"checks": checks, "passed": all(c["passed"] for c in checks if c["name"] in ("Hardware config", "Documentation", "License", "Compliance config")), "total": len(checks), "passed_count": sum(1 for c in checks if c["passed"])}
