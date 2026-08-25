from typing import Dict, List, Any
from src.core.asset_model import S3Asset

class S3SyncEngine:
    @staticmethod
    def plan_sync(local: Dict[str, S3Asset], remote: Dict[str, S3Asset]) -> Dict[str, List[str]]:
        to_upload = [k for k, asset in local.items() if k not in remote or remote[k].content_hash != asset.content_hash]
        to_delete = [k for k in remote if k not in local]
        unchanged = [k for k in local if k in remote and remote[k].content_hash == local[k].content_hash]
        return {"upload": to_upload, "delete": to_delete, "unchanged": unchanged}
