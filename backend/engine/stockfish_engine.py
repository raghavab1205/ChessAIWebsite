import chess
from stockfish import Stockfish
import os

STOCKFISH_PATH = r"C:\Users\Raghava\Downloads\stockfish-windows-x86-64-avx2\stockfish\stockfish-windows-x86-64-avx2.exe"

class StockfishEngine:
    def __init__(self, depth: int = 15):
        try:
            self.engine = Stockfish(
                path=STOCKFISH_PATH,
                depth=depth,
                parameters={
                    "Threads": 2,
                    "Minimum Thinking Time": 30
                }
            )
            self.available = True
            print("✅ Stockfish loaded")
        except Exception as e:
            print("❌ Stockfish unavailable:", e)
            self.available = False

    def suggest_from_fen(self, fen: str, n: int = 3):
        if not self.available:
            return []

        self.engine.set_fen_position(fen)
        moves = self.engine.get_top_moves(n)

        results = []

        for m in moves:
            mate = m.get("Mate")

            if mate is not None:
                score = 10.0 if mate > 0 else -10.0
            else:
                score = m.get("Centipawn", 0) / 100.0

            results.append({
                "uci": m["Move"],
                "engine_eval": score
            })

        return results

