class SafetyValidator:
    def validate_process_output(self, output: dict) -> bool:
        """
        Validates the output of an automated process against safety standards.
        """
        if "error" in output:
            return False
            
        # Check if manual effort saved is recorded
        if "manual_effort_saved" not in output:
            return False
            
        return True

    def run_sdlc_checks(self):
        """
        Simulates SDLC compliance checks.
        """
        checks = [
            "Code Review",
            "Unit Tests",
            "Integration Tests",
            "Security Scan",
            "Compliance Validation"
        ]
        results = {check: "Passed" for check in checks}
        return results
