import subprocess,tempfile
from app.validators.base_validator import BaseValidator
class PHPValidator(BaseValidator):
    def validate(self,code):
        with tempfile.NamedTemporaryFile(suffix='.php',delete=False,mode='w') as f:
            f.write(code);p=f.name
        r=subprocess.run(['php','-l',p],capture_output=True,text=True)
        return {'valid':r.returncode==0,'issues':[] if r.returncode==0 else [{'line':None,'message':r.stderr}]}
