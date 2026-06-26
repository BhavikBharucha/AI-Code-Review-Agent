import ast

from app.analyzers.base_analyzer import BaseAnalyzer


class ExceptionAnalyzer(BaseAnalyzer):

    def analyze(self, code: str, language: str):

        if language != "python":
            return []

        issues = []

        tree = ast.parse(code)

        for node in ast.walk(tree):

            if isinstance(node, ast.ExceptHandler):

                if (
                    len(node.body) == 1
                    and isinstance(node.body[0], ast.Pass)
                ):

                    issues.append({
                        "line": node.lineno,
                        "severity": "MEDIUM",
                        "type": "EMPTY_EXCEPTION",
                        "message": "Empty exception block detected."
                    })

        return issues