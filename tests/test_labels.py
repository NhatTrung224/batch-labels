import unittest
from labels.qr_payload import encode_payload, verify_payload


class TestBatchLabels(unittest.TestCase):
    def test_encode_and_verify(self):
        p = encode_payload("LOT-2026-09")
        self.assertTrue(p.startswith("v1:LOT-2026-09:"))
        self.assertTrue(verify_payload(p))
        self.assertFalse(verify_payload("v1:LOT-2026-99:deadbeef"))


if __name__ == "__main__":
    unittest.main()
