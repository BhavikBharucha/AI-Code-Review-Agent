from app.validators.python_validator import PythonValidator
from app.validators.javascript_validator import JavaScriptValidator
from app.validators.php_validator import PHPValidator
class ValidatorFactory:
    @staticmethod
    def get(lang):
        return {'python':PythonValidator(),'javascript':JavaScriptValidator(),'php':PHPValidator()}.get(lang)
