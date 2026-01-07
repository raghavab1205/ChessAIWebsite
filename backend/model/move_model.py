from config.db import moves
from datetime import datetime
from bson import ObjectId

def store_move(
    game_id: str,
    move_number: int,
    player: str,
    uci: str,
    san: str,
    fen_before: str,
    fen_after: str,
    top_suggestions: list | None = None
):
    move_doc = {
        "game_id": ObjectId(game_id),
        "move_number": move_number,
        "player": player,
        "uci": uci,
        "san": san,
        "fen_before": fen_before,
        "fen_after": fen_after,
        "top_suggestions": top_suggestions or [],
        "timestamp": datetime.utcnow()
    }
    moves.insert_one(move_doc)

def get_game_moves(game_id: str):
    return list(
        moves.find({"game_id": ObjectId(game_id)})
        .sort("move_number", 1)
    )

def get_move_by_number(game_id: str, move_number: int):
    return moves.find_one({
        "game_id": ObjectId(game_id),
        "move_number": move_number
    })
