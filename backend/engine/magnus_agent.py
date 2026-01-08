import os
import chess
import numpy as np
from tensorflow.keras.models import load_model # type: ignore

# =====================================================
# COPIED FROM new_logic.py (UNCHANGED)
# =====================================================

# >>>>>>> PASTE encode_board EXACTLY AS-IS <<<<<<<
def encode_board(board):
    state = np.zeros((8, 8, 17), dtype=np.float32)
    piece_idx = {chess.PAWN: 0, chess.KNIGHT: 1, chess.BISHOP: 2, 
                 chess.ROOK: 3, chess.QUEEN: 4, chess.KING: 5}
    
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece:
            row, col = divmod(square, 8)
            plane = piece_idx[piece.piece_type] + (6 if piece.color == chess.BLACK else 0)
            state[row, col, plane] = 1.0
    
    # Metadata planes
    state[:, :, 12] = 1.0 if board.turn == chess.WHITE else 0.0
    state[:, :, 13] = 1.0 if board.has_kingside_castling_rights(chess.WHITE) else 0.0
    state[:, :, 14] = 1.0 if board.has_queenside_castling_rights(chess.WHITE) else 0.0
    state[:, :, 15] = 1.0 if board.has_kingside_castling_rights(chess.BLACK) else 0.0
    state[:, :, 16] = 1.0 if board.has_queenside_castling_rights(chess.BLACK) else 0.0
    
    return state


# >>>>>>> PASTE MoveMapper CLASS EXACTLY AS-IS <<<<<<<
class MoveMapper:
    def encode(self, move):
        return hash(str(move)) % 4672
    
    def decode(self, idx):
        return chess.Move.from_uci("e2e4")


# >>>>>>> PASTE get_legal_mask EXACTLY AS-IS <<<<<<<
def get_legal_mask(board, move_mapper):
    mask = np.zeros(4672)
    for move in board.legal_moves:
        mask[move_mapper.encode(move)] = 1.0
    return mask


# =====================================================
# MAGNUS AGENT (UNCHANGED LOGIC)
# =====================================================

ENGINE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(ENGINE_DIR, r"magnus_master_agent.h5.h5")


class MagnusAgent:
    """
    DO NOT MODIFY LOGIC.
    Inference-only Magnus RL agent.
    """

    def __init__(self):
        self.move_mapper = MoveMapper()
        self.model = load_model(MODEL_PATH, compile=False)

    def select_move(self, board: chess.Board) -> chess.Move:
        # --- THIS METHOD MUST REMAIN IDENTICAL ---
        board_tensor = encode_board(board)
        board_tensor = np.expand_dims(board_tensor, axis=0)

        policy = self.model.predict(board_tensor, verbose=0)[0]

        mask = get_legal_mask(board, self.move_mapper)
        policy *= mask

        if policy.sum() == 0:
            return np.random.choice(list(board.legal_moves))

        best_idx = int(np.argmax(policy))
        move = self.move_mapper.decode(best_idx)

        if move in board.legal_moves:
            return move

        return np.random.choice(list(board.legal_moves))
