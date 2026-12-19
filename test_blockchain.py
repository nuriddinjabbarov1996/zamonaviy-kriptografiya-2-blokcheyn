"""simple_blockchain moduli uchun avtomatik sinovlar."""

import unittest

from simple_blockchain import Blockchain


class BlockchainTests(unittest.TestCase):
    def setUp(self) -> None:
        self.blockchain = Blockchain(difficulty=2)

    def test_genesis_chain_is_valid(self) -> None:
        valid, _ = self.blockchain.validate()
        self.assertTrue(valid)
        self.assertEqual(len(self.blockchain.chain), 1)

    def test_new_block_is_linked_to_previous_block(self) -> None:
        block = self.blockchain.add_block({"event": "Sinov"})
        self.assertEqual(block["previous_hash"], self.blockchain.chain[0]["hash"])
        self.assertTrue(block["hash"].startswith("00"))
        self.assertTrue(self.blockchain.validate()[0])

    def test_changed_data_invalidates_chain(self) -> None:
        self.blockchain.add_block({"amount": 10})
        self.blockchain.chain[1]["data"]["amount"] = 999
        valid, message = self.blockchain.validate()
        self.assertFalse(valid)
        self.assertIn("xeshi mos emas", message)

    def test_changed_previous_hash_invalidates_chain(self) -> None:
        self.blockchain.add_block({"event": "Birinchi"})
        self.blockchain.add_block({"event": "Ikkinchi"})
        self.blockchain.chain[2]["previous_hash"] = "f" * 64
        self.assertFalse(self.blockchain.validate()[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
