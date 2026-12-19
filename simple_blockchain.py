"""Sodda blokcheynning o'quv modeli.

Bu modul bitta jarayonda ishlaydi. U taqsimlangan tarmoq, haqiqiy konsensus,
raqamli imzo, doimiy saqlash yoki ishlab chiqarish darajasidagi xavfsizlikni
amalga oshirmaydi.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
from datetime import datetime, timezone
from typing import Any


Block = dict[str, Any]


class Blockchain:
    """SHA-256 va soddalashtirilgan PoW asosidagi bloklar zanjiri."""

    def __init__(self, difficulty: int = 4) -> None:
        if not 1 <= difficulty <= 6:
            raise ValueError("difficulty 1 va 6 oralig'ida bo'lishi kerak")
        self.difficulty = difficulty
        self.chain: list[Block] = []
        self.chain.append(
            self._mine_block(
                index=0,
                data={"message": "Boshlang'ich blok"},
                previous_hash="0" * 64,
            )
        )

    @staticmethod
    def _canonical_bytes(value: dict[str, Any]) -> bytes:
        """Lug'atni barqaror JSON baytlar ketma-ketligiga o'tkazadi."""
        text = json.dumps(
            value,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
        )
        return text.encode("utf-8")

    @classmethod
    def calculate_hash(cls, block_without_hash: dict[str, Any]) -> str:
        return hashlib.sha256(cls._canonical_bytes(block_without_hash)).hexdigest()

    def _mine_block(self, index: int, data: dict[str, Any], previous_hash: str) -> Block:
        block: Block = {
            "index": index,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "data": copy.deepcopy(data),
            "previous_hash": previous_hash,
            "nonce": 0,
        }
        prefix = "0" * self.difficulty

        while True:
            digest = self.calculate_hash(block)
            if digest.startswith(prefix):
                block["hash"] = digest
                return block
            block["nonce"] += 1

    def add_block(self, data: dict[str, Any]) -> Block:
        if not isinstance(data, dict) or not data:
            raise ValueError("data bo'sh bo'lmagan JSON obyekt bo'lishi kerak")
        previous = self.chain[-1]
        block = self._mine_block(
            index=len(self.chain),
            data=data,
            previous_hash=previous["hash"],
        )
        self.chain.append(block)
        return copy.deepcopy(block)

    def validate(self) -> tuple[bool, str]:
        if not self.chain:
            return False, "Zanjir bo'sh"

        prefix = "0" * self.difficulty
        required = {"index", "timestamp", "data", "previous_hash", "nonce", "hash"}

        for position, block in enumerate(self.chain):
            if set(block) != required:
                return False, f"{position}-blok maydonlari noto'g'ri"
            if block["index"] != position:
                return False, f"{position}-blok indeksi noto'g'ri"

            stored_hash = block["hash"]
            content = {key: value for key, value in block.items() if key != "hash"}
            if self.calculate_hash(content) != stored_hash:
                return False, f"{position}-blok xeshi mos emas"
            if not stored_hash.startswith(prefix):
                return False, f"{position}-blok ish isbotidan o'tmadi"

            expected_previous = "0" * 64 if position == 0 else self.chain[position - 1]["hash"]
            if block["previous_hash"] != expected_previous:
                return False, f"{position}-blok oldingi blokka noto'g'ri bog'langan"

        return True, "Zanjir yaxlit"

    def as_dict(self) -> dict[str, Any]:
        valid, reason = self.validate()
        return {
            "difficulty": self.difficulty,
            "length": len(self.chain),
            "valid": valid,
            "validation_message": reason,
            "chain": copy.deepcopy(self.chain),
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="Sodda blokcheyn o'quv modeli")
    parser.add_argument("--difficulty", type=int, default=4, help="PoW qiyinligi: 1..6")
    parser.add_argument("--tamper", action="store_true", help="Buzishni aniqlash tajribasi")
    args = parser.parse_args()

    blockchain = Blockchain(difficulty=args.difficulty)
    blockchain.add_block({"sender": "Ali", "receiver": "Vali", "amount": 25})
    blockchain.add_block({"event": "Hujjat tasdiqlandi", "document_id": "DOC-2026-01"})

    if args.tamper:
        blockchain.chain[1]["data"]["amount"] = 2500

    print(json.dumps(blockchain.as_dict(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
