from pathlib import Path

class HardwareComplianceCheck:
    def check(self, path: Path) -> dict:
        checks = []
        has_config = (path / ".openhardwarekit" / "compliance.json").exists()
        checks.append({"standard": "OPEN-HARDWARE", "name": "Open Hardware", "passed": has_config, "detail": "Open hardware config found" if has_config else "No open hardware config"})
        has_license = any(f.name.startswith("LICENSE") for f in path.iterdir() if f.is_file())
        checks.append({"standard": "CERN-OHL", "name": "Hardware License", "passed": has_license, "detail": "License found" if has_license else "No license"})
        has_security = any(f.name == "SECURITY.md" for f in path.iterdir() if f.is_file())
        checks.append({"standard": "SECURITY", "name": "Security Policy", "passed": has_security, "detail": "Security policy found" if has_security else "No security policy"})
        has_docs = any(f.name.startswith("README") for f in path.iterdir() if f.is_file())
        checks.append({"standard": "DOCUMENTATION", "name": "Documentation", "passed": has_docs, "detail": "Documentation found" if has_docs else "No documentation"})
        has_designs = any(f.suffix in (".kicad_pcb", ".brd", ".sch") for f in path.rglob("*") if f.is_file())
        checks.append({"standard": "OPEN-HARDWARE", "name": "Design Files", "passed": has_designs, "detail": "Open design files found" if has_designs else "No design files"})
        has_governance = any(f.name == "GOVERNANCE.md" for f in path.iterdir() if f.is_file())
        checks.append({"standard": "GOVERNANCE", "name": "Governance", "passed": has_governance, "detail": "Governance found" if has_governance else "No governance"})
        required_passed = all(c["passed"] for c in checks if c["standard"] in ("OPEN-HARDWARE", "SECURITY", "GOVERNANCE"))
        return {"checks": checks, "passed": required_passed, "total": len(checks), "passed_count": sum(1 for c in checks if c["passed"])}
