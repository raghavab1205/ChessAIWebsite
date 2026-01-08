# controller/analysis_controller.py

from flask import Blueprint, request, jsonify
from engine import StockfishEngine

analysis_bp = Blueprint("analysis", __name__)
engine = StockfishEngine()

@analysis_bp.route("/suggest", methods=["POST"])
def suggest():
    fen = request.json["fen"]
    suggestions = engine.suggest_from_fen(fen)
    return jsonify(suggestions)
