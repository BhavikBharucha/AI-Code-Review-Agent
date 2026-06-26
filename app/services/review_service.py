from app.services.language_service import LanguageService
from app.validators.validator_factory import ValidatorFactory
from app.analyzers.style.style_analyzer import StyleAnalyzer
from app.analyzers.security.security_analyzer import SecurityAnalyzer
from app.analyzers.complexity.complexity_analyzer import ComplexityAnalyzer
from app.analyzers.style.exception_analyzer import ExceptionAnalyzer

class ReviewService:
    async def review(self, files):

        results = []

        language_service = LanguageService()

        style_analyzer = StyleAnalyzer()
        security_analyzer = SecurityAnalyzer()
        complexity_analyzer = ComplexityAnalyzer()
        exception_analyzer = ExceptionAnalyzer()

        for file in files:

            content = await file.read()

            code = content.decode(
                "utf-8",
                errors="ignore"
            )

            language = language_service.detect(
                file.filename
            )

            validator = ValidatorFactory.get(
                language
            )

            # Default response
            syntax_result = {
                "valid": True,
                "issues": []
            }

            # ------------------------
            # Syntax Validation
            # ------------------------

            if validator:

                syntax_result = validator.validate(
                    code
                )

            issues = []

            issues.extend(
                syntax_result["issues"]
            )

            # ------------------------
            # Static Analysis
            # ------------------------

            if syntax_result["valid"]:

                issues.extend(
                    style_analyzer.analyze(
                        code,
                        language
                    )
                )

                issues.extend(
                    security_analyzer.analyze(
                        code,
                        language
                    )
                )

                issues.extend(
                    complexity_analyzer.analyze(
                        code,
                        language
                    )
                )

                issues.extend(
                    exception_analyzer.analyze(
                        code,
                        language
                    )
                )

            results.append({
                "file_name": file.filename,
                "language": language,
                "syntax_valid": syntax_result["valid"],
                "issues": issues
            })

        return {
            "total_files": len(files),
            "results": results
        }
