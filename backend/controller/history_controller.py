from flask import Blueprint, jsonify
from model.move_model import get_game_moves
from model.game_model import get_user_games

history_bp = Blueprint("history", __name__)

@history_bp.route("/game/<game_id>", methods=["GET"])
def replay_game(game_id):
    """
    Return all moves of a game in correct order for replay.
    """
    moves = get_game_moves(game_id)

    if not moves:
        return jsonify({"error": "No moves found for this game"}), 404

    for m in moves:
        m["_id"] = str(m["_id"])
        m["game_id"] = str(m["game_id"])

    return jsonify(moves)


@history_bp.route("/user/<user_id>", methods=["GET"])
def user_history(user_id):
    """
    Return all games played by a user.
    """
    games = get_user_games(user_id)

    if not games:
        return jsonify([])

    for g in games:
        g["_id"] = str(g["_id"])
        g["user_id"] = str(g["user_id"])

    return jsonify(games)
