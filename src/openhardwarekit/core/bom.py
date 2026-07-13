from pathlib import Path; import json, csv

class BOMGenerator:
    def generate(self, path: Path) -> dict:
        components = []
        bom_file = None
        for fname in ["bom.csv", "BOM.csv", "bill_of_materials.csv"]:
            if (path / fname).exists():
                bom_file = path / fname
                break
        if bom_file:
            try:
                with open(bom_file) as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        components.append(dict(row))
            except: pass
        if not components:
            components = [{"ref": "R1", "value": "10k", "package": "0402", "qty": 1, "description": "Placeholder - update BOM"}]
        total_parts = sum(c.get("qty", 1) for c in components)
        return {"components": components, "total_components": len(components), "total_parts": total_parts, "bom_file": str(bom_file) if bom_file else "generated"}
