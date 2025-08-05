import requests
from typing import List, Optional, Dict


class GenderizeClient:
    BASE_URL = "https://api.genderize.io/"

    def __init__(self, api_key: Optional[str] = None) -> None:
        self.api_key = api_key

    def get_gender(self, name: str) -> Optional[Dict[str, str]]:
        """Get predicted gender for a single name."""
        params = {"name": name}
        if self.api_key:
            params["apikey"] = self.api_key

        try:
            response = requests.get(self.BASE_URL, params=params, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.RequestException:
            return None

    def get_multiple_genders(self, names: List[str]) -> List[Dict[str, str]]:
        """Get predicted genders for a list of names."""
        params = [("name[]", name) for name in names]
        if self.api_key:
            params.append(("apikey", self.api_key))

        try:
            response = requests.get(self.BASE_URL, params=params, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.RequestException:
            return []
