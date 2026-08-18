import hashlib

class S3Asset:
    def __init__(self, key: str, size: int, content_hash: str):
        self.key = key
        self.size = size
        self.content_hash = content_hash

    @staticmethod
    def calculate_hash(data: bytes) -> str:
        return hashlib.sha256(data).hexdigest()
