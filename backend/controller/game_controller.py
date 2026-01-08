from flask import Blueprint, request, jsonify
import chess

from engine import (
    create_board,
    apply_move,
    is_game_over,
    MagnusAgent,
    StockfishEngine
)

from model.game_model import create_game, end_game
from model.move_model import store_move

game_bp = Blueprint("game", __name__)

# Load engines ONCE
agent = MagnusAgent()
stockfish = StockfishEngine()

@game_bp.route("/start", methods=["POST"])
def start_game():
    data = request.json
    user_id = data["user_id"]

    game_id = create_game(user_id)

    return jsonify({
        "game_id": game_id,
        "fen": chess.STARTING_FEN
    })

@game_bp.route("/move", methods=["POST"])
def play_move():
    data = request.json

    game_id = data["game_id"]
    fen = data["fen"]
    user_move = data["move"]

    board = create_board(fen)

    # ---------- Human move ----------
    fen_before = board.fen()
    board = apply_move(board, user_move)

    store_move(
        game_id=game_id,
        move_number=len(board.move_stack),
        player="white",
        uci=user_move,
        fen_before=fen_before,
        fen_after=board.fen()
    )

    # ---------- Check game end ----------
    status = is_game_over(board)
    if status["over"]:
        end_game(
            game_id=game_id,
            result=status["result"],
            termination="checkmate" if status.get("checkmate") else "draw",
            final_fen=board.fen()
        )
        return jsonify({
            "fen": board.fen(),
            "status": status
        })

    # ---------- AI move ----------
    ai_move = agent.select_move(board)
    fen_before_ai = board.fen()
    board.push(ai_move)

    store_move(
        game_id=game_id,
        move_number=len(board.move_stack),
        player="black",
        uci=ai_move.uci(),
        fen_before=fen_before_ai,
        fen_after=board.fen()
    )

    # ---------- Suggestions ----------
    suggestions = stockfish.suggest_from_fen(board.fen())

    return jsonify({
        "fen": board.fen(),
        "ai_move": ai_move.uci(),
        "suggestions": suggestions
    })