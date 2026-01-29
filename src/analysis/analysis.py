import subprocess
import json
import os
import sys
import tempfile

class StaticAnalyzer:
    def __init__(self):
        pass

    def run_pylint(self, code_content):
        """
        Runs pylint on the provided code content string.
        Returns a list of issues.
        """
        # Create a temporary file to run pylint on
        with tempfile.NamedTemporaryFile(delete=False, suffix=".py", mode='w', encoding='utf-8') as temp_file:
            temp_file.write(code_content)
            temp_file_path = temp_file.name

        try:
            # Run pylint using python -m pylint to ensure it is found
            # output-format=json to parse easily
            result = subprocess.run(
                [sys.executable, "-m", "pylint", temp_file_path, "--output-format=json", "--disable=C0111,C0103"], # specific simple config
                capture_output=True,
                text=True
            )
            
            # Pylint returns non-zero exit code if issues found, so we don't check returncode for failure
            # unless stderr is populated and stdout is empty.
            
            output = result.stdout
            if not output:
                 return []
            
            try:
                issues = json.loads(output)
                return issues
            except json.JSONDecodeError:
                return [{"type": "error", "message": "Failed to parse pylint output", "details": output}]

        except Exception as e:
            return [{"type": "error", "message": f"Static Analysis Failed: {e}"}]
        finally:
            # Clean up temp file
            if os.path.exists(temp_file_path):
                os.remove(temp_file_path)

    def analyze(self, code_content, language="python"):
        if language.lower() == "python":
            return self.run_pylint(code_content)
        else:
            return [{"type": "info", "message": f"Static analysis for {language} not yet implemented."}]
