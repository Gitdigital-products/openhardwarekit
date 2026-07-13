from pathlib import Path; from datetime import datetime, timezone

class HardwareAuditor:
    def audit(self, path: Path) -> dict:
        findings = []; recommendations = []
        config_files = [f for f in path.iterdir() if f.is_file() and f.name.endswith((".yaml",".yml",".json"))]
        for cfg in config_files:
            try:
                content = cfg.read_text()
                if "hardware" in content.lower() or "pcb" in content.lower():
                    findings.append({"type": "config", "file": cfg.name, "detail": "Hardware configuration found"})
                if "license" in content.lower():
                    recommendations.append({"type": "licensing", "detail": "Ensure CERN-OHL or equivalent hardware license"})
            except: pass
        has_compliance = (path / ".openhardwarekit" / "compliance.json").exists()
        if has_compliance:
            findings.append({"type": "compliance", "detail": "Compliance configuration present"})
        if not any(f.name == "SECURITY.md" for f in path.iterdir() if f.is_file()):
            recommendations.append({"type": "security", "detail": "Add SECURITY.md for vulnerability reporting"})
        return {"findings": findings, "recommendations": recommendations, "total_findings": len(findings), "total_recommendations": len(recommendations), "audited_at": datetime.now(timezone.utc).isoformat()}
