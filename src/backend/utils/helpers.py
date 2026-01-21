import json
import os
from typing import Dict, List
from .config import SCHEME_FILES_PATH

def load_scheme_data() -> Dict[str, str]:
    schemes = {}
    for filename in os.listdir(SCHEME_FILES_PATH):
        if filename.endswith(".txt"):
            with open(os.path.join(SCHEME_FILES_PATH, filename), "r", encoding="utf-8") as f:
                schemes[filename.replace(".txt", "")] = f.read()
    return schemes

def load_user_data() -> List[dict]:
    with open(os.path.join(SCHEME_FILES_PATH, "sample_users.json"), "r", encoding="utf-8") as f:
        return json.load(f)

def normalize_text(text: str) -> str:
    return " ".join(text.strip().split())
