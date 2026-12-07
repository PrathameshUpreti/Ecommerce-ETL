import requests
import json
from .config import API_BASE, DATA_DIR, ENDPOINTS


def extract_data(name: str) -> str:

    response = requests.get(API_BASE + ENDPOINTS[name],timeout=30)

    response.raise_for_status()

    data= response.json()

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = DATA_DIR / f"{name}.json"

    with path.open("w", encoding="utf-8") as f:

        json.dump(data , f)

    return str(path)