import hashlib


def encode_payload(batch_id: str, version: str = "v1") -> str:
    clean = batch_id.strip()
    if not clean:
        raise ValueError("batch_id cannot be empty")
    checksum = hashlib.sha256(f"{version}:{clean}".encode("utf-8")).hexdigest()[:8]
    return f"{version}:{clean}:{checksum}"


def verify_payload(payload: str) -> bool:
    parts = payload.split(":")
    if len(parts) != 3:
        return False
    version, batch_id, checksum = parts
    expected = hashlib.sha256(f"{version}:{batch_id}".encode("utf-8")).hexdigest()[:8]
    return checksum == expected
