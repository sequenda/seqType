import json
import random
from pathlib import Path
from typing import List, Dict

BASE_DIR = Path(__file__).resolve().parent.parent
LANGUAGES_DIR = BASE_DIR / "assets" / "languages"

class TextProvider:
    def __init__(self, default_language: str = "english"):
        self.default_language = default_language
        self._word_cache: Dict[str, List[str]] = {}

    def _load_language_file(self, language_name: str) -> List[str]:
        if language_name in self._word_cache:
            return self._word_cache[language_name]

        file_path = LANGUAGES_DIR / f"{language_name}.json"
        
        if not file_path.exists():
            raise FileNotFoundError(f"Language file not found at: {file_path}")

        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        words = data.get("words", [])
        self._word_cache[language_name] = words
        return words

    def generate_word_pool(self, count: int = 10, language: str = None) -> list[str] | None:
        language_chosen = language or self.default_language
        try:
            words = self._load_language_file(language_chosen)
        except FileNotFoundError:
            return None

        selected_words = random.choices(words, k=count)
        
        return " ".join(selected_words)