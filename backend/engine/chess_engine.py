import chess

def create_board(fen: str | None = None) -> chess.Board:
    """
    Create a chess board from FEN or start position.
    """
    return chess.Board(fen) if fen else chess.Board()


def apply_move(board: chess.Board, uci_move: str) -> chess.Board:
    """
    Apply a move to the board and return updated board.
    """
    move = chess.Move.from_uci(uci_move)

    if move not in board.legal_moves:
        raise ValueError(f"Illegal move: {uci_move}")

    board.push(move)
    return board


def is_game_over(board: chess.Board) -> dict:
    """
    Check if game is over and return status.
    """
    if not board.is_game_over():
        return {"over": False}

    return {
        "over": True,
        "result": board.result(),
        "checkmate": board.is_checkmate(),
        "stalemate": board.is_stalemate()
    }
