from flask import Flask
from flask_cors import CORS
from controller.game_controller import game_bp
from controller.analysis_controller import analysis_bp
from controller.history_controller import history_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(game_bp, url_prefix="/game")
app.register_blueprint(analysis_bp, url_prefix="/analysis")
app.register_blueprint(history_bp, url_prefix="/history")

if __name__ == "__main__":
    app.run(debug=True)
