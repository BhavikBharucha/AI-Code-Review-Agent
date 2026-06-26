import ast
from app.validators.base_validator import BaseValidator
class PythonValidator(BaseValidator):
    def validate(self,code):
        try:
            ast.parse(code);return {'valid':True,'issues':[]}
        except SyntaxError as e:
            return {'valid':False,'issues':[{'line':e.lineno,'message':str(e)}]}
