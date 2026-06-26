import re

from app.analyzers.base_analyzer import BaseAnalyzer


class SecurityAnalyzer(BaseAnalyzer):

    SECRET_PATTERNS = [
        re.compile(r"password\s*=", re.IGNORECASE),
        re.compile(r"secret\s*=", re.IGNORECASE),
        re.compile(r"api[_-]?key\s*=", re.IGNORECASE),
        re.compile(r"token\s*=", re.IGNORECASE),
    ]

    def analyze(self, code: str, language: str):

        issues = []

        lines = code.splitlines()

        for index, line in enumerate(lines, start=1): #enumerate() is a built-in Python function that lets you loop over a sequence while also keeping track of the index of each item

            for pattern in self.SECRET_PATTERNS:

                if pattern.search(line):

                    issues.append({
                        "line": index,
                        "severity": "HIGH",
                        "type": "SECRET",
                        "message": "Possible hardcoded secret detected."
                    })

        return issues