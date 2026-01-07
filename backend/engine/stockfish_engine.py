import chess
from stockfish import Stockfish
import os

STOCKFISH_PATH = os.getenv(
    "C:\Users\Raghava\Downloads\stockfish-windows-x86-64-avx2\stockfish\stockfish-windows-x86-64-avx2.exe",
    "stockfish"  # works if stockfish is in PATH
)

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

    def top_moves(self, board: chess.Board, n: int = 3):
        """
        Return top-n Stockfish moves with evaluation.
        """
        if not self.available:
            return []

        try:
            self.engine.set_fen_position(board.fen())
            moves = self.engine.get_top_moves(n)
        except Exception:
            return []

        results = []

        for m in moves:
            # Handle centipawn vs mate
            if "Mate" in m:
                score = 10.0 if m["Mate"] > 0 else -10.0
            else:
                score = m.get("Centipawn", 0) / 100.0

            results.append({
                "uci": m["Move"],
                "engine_eval": score
            })

        return results

