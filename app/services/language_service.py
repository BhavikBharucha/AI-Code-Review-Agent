from pathlib import Path
from app.constants.language_map import LANGUAGE_MAP
class LanguageService:
    def detect(self,name:str)->str:
        return LANGUAGE_MAP.get(Path(name).suffix.lower(),'unknown')
