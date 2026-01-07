from config.db import games
from datetime import datetime
from bson import ObjectId
import chess

def create_game(user_id: str):
    game = {
        "user_id": ObjectId(user_id),
        "opponent": "RL_Magnus",
        "start_fen": chess.STARTING_FEN,
        "end_fen": None,
        "result": None,
        "termination": None,
        "started_at": datetime.utcnow(),
        "ended_at": None
    }
    result = games.insert_one(game)
    return str(result.inserted_id)

def end_game(game_id: str, result: str, termination: str, final_fen: str):
    games.update_one(
        {"_id": ObjectId(game_id)},
        {"$set": {
            "result": result,
            "termination": termination,
            "end_fen": final_fen,
            "ended_at": datetime.utcnow()
        }}
    )

def get_game(game_id: str):
    return games.find_one({"_id": ObjectId(game_id)})

def get_user_games(user_id: str):
    return list(
        games.find({"user_id": ObjectId(user_id)})
        .sort("started_at", -1)
    )