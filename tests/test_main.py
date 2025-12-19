from src.automation.process_manager import ProcessManager
from src.ai_models.gen_ai import GenAIModel
from src.safety_checks.validator import SafetyValidator

def test_process_execution():
    pm = ProcessManager()
    result = pm.execute_process("proc_1")
    assert result["automation_status"] == "Success"
    assert "manual_effort_saved" in result

def test_ai_analysis():
    ai = GenAIModel()
    analysis = ai.analyze_risk("test_data")
    assert "risk_score" in analysis
    assert "ai_recommendation" in analysis

def test_validation():
    validator = SafetyValidator()
    sample_output = {
        "process_name": "Test Process",
        "automation_status": "Success",
        "manual_effort_saved": "45%"
    }
    assert validator.validate_process_output(sample_output) == True
