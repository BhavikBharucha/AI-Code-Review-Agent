import subprocess,tempfile,re
from app.validators.base_validator import BaseValidator
class JavaScriptValidator(BaseValidator):
    def validate(self,code):
        with tempfile.NamedTemporaryFile(suffix='.js',delete=False,mode='w') as f:
            f.write(code);p=f.name
        r=subprocess.run(['node','--check',p],capture_output=True,text=True)
        if r.returncode==0:return {'valid':True,'issues':[]}
        m=re.search(r':(\d+)',r.stderr)
        return {'valid':False,'issues':[{'line':int(m.group(1)) if m else None,'message':r.stderr}]}
