from pathlib import Path
from openhardwarekit.core.validator import HardwareValidator
from openhardwarekit.core.bom import BOMGenerator
from openhardwarekit.compliance.hw_check import HardwareComplianceCheck
from openhardwarekit.compliance.audit import HardwareAuditor

def test_validate_ok(hw_project):
    assert HardwareValidator().validate(hw_project)["passed"] is True
def test_validate_bad(empty_hw):
    assert HardwareValidator().validate(empty_hw)["passed"] is False
def test_bom(hw_project):
    assert BOMGenerator().generate(hw_project)["total_components"] > 0
def test_compliance_ok(hw_project):
    assert HardwareComplianceCheck().check(hw_project)["passed"] is True
def test_compliance_bad(empty_hw):
    assert HardwareComplianceCheck().check(empty_hw)["passed"] is False
def test_audit(hw_project):
    assert HardwareAuditor().audit(hw_project)["total_findings"] > 0
