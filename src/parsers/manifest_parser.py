import json
from typing import Dict
from src.core.asset_model import S3Asset

class ManifestParser:
    @staticmethod
    def parse_json_manifest(raw_json: str) -> Dict[str, S3Asset]:
        data = json.loads(raw_json)
        return {item["key"]: S3Asset(item["key"], item["size"], item["hash"]) for item in data}
