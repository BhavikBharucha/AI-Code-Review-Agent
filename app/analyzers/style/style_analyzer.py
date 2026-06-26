import re #Imports Python's regular expression (regex) module

from app.analyzers.base_analyzer import BaseAnalyzer


class StyleAnalyzer(BaseAnalyzer):

    TODO_PATTERN = re.compile(r"\b(TODO|FIXME)\b", re.IGNORECASE)

    PRINT_PATTERNS = {
        "python": re.compile(r"\bprint\s*\("),
        "javascript": re.compile(r"\bconsole\.log\s*\("),
        "php": re.compile(r"\becho\b")
    }

    def analyze(self, code: str, language: str) -> list[dict]:

        issues = []

        lines = code.splitlines()

        for index, line in enumerate(lines, start=1): #enumerate() is a built-in Python function that lets you loop over a sequence while also keeping track of the index of each item

            if self.TODO_PATTERN.search(line):
                issues.append({
                    "line": index,
                    "severity": "LOW",
                    "type": "TODO",
                    "message": "TODO/FIXME found."
                })

            pattern = self.PRINT_PATTERNS.get(language)

            if pattern and pattern.search(line):

                issues.append({
                    "line": index,
                    "severity": "LOW",
                    "type": "DEBUG",
                    "message": "Debug statement found."
                })

        return issues