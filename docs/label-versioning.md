# QR Label Versioning Guidelines

- Prefix encoded batch payloads with a schema version (e.g., `v1:`).
- Include compact batch ID and checksum digest for offline scans.
- Avoid embedding mutable warehouse locations inside static QR codes.
