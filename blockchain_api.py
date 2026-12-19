"""Sodda blokcheyn uchun Flask asosidagi mahalliy amaliy interfeys."""

from __future__ import annotations

import os
from typing import Any

from flask import Flask, jsonify, request

from simple_blockchain import Blockchain


def create_app(difficulty: int = 4) -> Flask:
    app = Flask(__name__)
    app.config["BLOCKCHAIN"] = Blockchain(difficulty=difficulty)

    def get_blockchain() -> Blockchain:
        return app.config["BLOCKCHAIN"]

    @app.get("/api/health")
    def health() -> tuple[Any, int]:
        return jsonify({"status": "ok"}), 200

    @app.get("/api/chain")
    def get_chain() -> tuple[Any, int]:
        return jsonify(get_blockchain().as_dict()), 200

    @app.get("/api/chain/validate")
    def validate_chain() -> tuple[Any, int]:
        valid, message = get_blockchain().validate()
        status = 200 if valid else 409
        return jsonify({"valid": valid, "message": message}), status

    @app.post("/api/blocks")
    def mine_block() -> tuple[Any, int]:
        body = request.get_json(silent=True)
        if not isinstance(body, dict) or not isinstance(body.get("data"), dict):
            return jsonify({"error": "So'rovda data nomli JSON obyekt bo'lishi kerak"}), 400
        try:
            block = get_blockchain().add_block(body["data"])
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        return jsonify({"message": "Yangi blok yaratildi", "block": block}), 201

    return app


if __name__ == "__main__":
    difficulty = int(os.getenv("BLOCKCHAIN_DIFFICULTY", "4"))
    port = int(os.getenv("PORT", "5000"))
    create_app(difficulty=difficulty).run(
        host="127.0.0.1",
        port=port,
        debug=False,
    )
