import sys, json, argparse; from pathlib import Path; from openhardwarekit import __version__

def build_parser():
    p = argparse.ArgumentParser(prog="openhardwarekit", description="OpenHardwareKit - Open Hardware Design Toolkit")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")
    sub.add_parser("init", help="Initialize hardware project").add_argument("name")
    sub.add_parser("validate", help="Validate hardware design").add_argument("path", nargs="?", default=".")
    sub.add_parser("bom", help="Generate bill of materials").add_argument("path", nargs="?", default=".")
    sub.add_parser("compliance", help="Check hardware compliance").add_argument("path", nargs="?", default=".")
    sub.add_parser("audit", help="Audit hardware design").add_argument("path", nargs="?", default=".")
    return p

def main(argv=None):
    args = build_parser().parse_args(argv)
    if not args.command:
        build_parser().print_help(); return 0
    if args.command == "init":
        from openhardwarekit.core.project import HardwareProject
        print(json.dumps(HardwareProject().create(args.name), indent=2)); return 0
    elif args.command == "validate":
        from openhardwarekit.core.validator import HardwareValidator
        r = HardwareValidator().validate(Path(args.path))
        [print(f"  [{'PASS' if c['passed'] else 'FAIL'}] {c['name']}: {c['detail']}") for c in r["checks"]]
        return 0 if r["passed"] else 1
    elif args.command == "bom":
        from openhardwarekit.core.bom import BOMGenerator
        print(json.dumps(BOMGenerator().generate(Path(args.path)), indent=2)); return 0
    elif args.command == "compliance":
        from openhardwarekit.compliance.hw_check import HardwareComplianceCheck
        r = HardwareComplianceCheck().check(Path(args.path))
        [print(f"  [{'PASS' if c['passed'] else 'FAIL'}] {c['standard']}: {c['detail']}") for c in r["checks"]]
        return 0 if r["passed"] else 1
    elif args.command == "audit":
        from openhardwarekit.compliance.audit import HardwareAuditor
        print(json.dumps(HardwareAuditor().audit(Path(args.path)), indent=2)); return 0

if __name__ == "__main__":
    sys.exit(main())
