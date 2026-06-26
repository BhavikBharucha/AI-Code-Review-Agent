import ast #Abstract Syntax Tree

from app.analyzers.base_analyzer import BaseAnalyzer


class ComplexityAnalyzer(BaseAnalyzer):

    MAX_FILE_LINES = 500

    MAX_FUNCTION_LINES = 50

    def analyze(self, code: str, language: str):

        issues = []

        lines = code.splitlines()

        if len(lines) > self.MAX_FILE_LINES:

            issues.append({
                "line": 1,
                "severity": "MEDIUM",
                "type": "FILE_SIZE",
                "message": "Large file detected."
            })

        if language != "python":
            return issues

        tree = ast.parse(code)

        for node in ast.walk(tree): #ast.walk() visits every node in the tree - Example: If the code has a function definition, it will visit that node and allow you to analyze it.

            if isinstance(node, ast.FunctionDef): #isinstance() checks whether the current node is a function definition - Example: If the node is a function definition, it will return True, and we can then analyze the function's size.

                size = node.end_lineno - node.lineno + 1

                if size > self.MAX_FUNCTION_LINES:

                    issues.append({
                        "line": node.lineno,
                        "severity": "MEDIUM",
                        "type": "FUNCTION_SIZE",
                        "message": f"Function contains {size} lines."
                    })

        return issues