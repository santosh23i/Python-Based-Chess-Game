import tkinter as tk
import chess

class ChessGUI:
    def __init__(self, root):

        
        self.root = root
        self.root.title("Tkinter Chess")
        self.board = chess.Board()
        self.selected_square = None

        # Unicode characters for chess pieces
        self.unicode_pieces = {
            'R': '♖', 'N': '♘', 'B': '♗', 'Q': '♕', 'K': '♔', 'P': '♙',
            'r': '♜', 'n': '♞', 'b': '♝', 'q': '♛', 'k': '♚', 'p': '♟'
        }

        self.canvas = tk.Canvas(root, width=400, height=400)
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.on_square_click)
        self.draw_board()

    def draw_board(self):
        self.canvas.delete("all")
        colors = ["#eeeed2", "#769656"]
        
        for rank in range(8):
            for file in range(8):
                sq = chess.square(file, 7 - rank)
                x1, y1 = file * 50, rank * 50
                x2, y2 = x1 + 50, y1 + 50

                # Highlight selected square
                color = "#bbcb2b" if sq == self.selected_square else colors[(rank + file) % 2]
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")

                # Draw piece
                piece = self.board.piece_at(sq)
                if piece:
                    text_color = "black" if piece.color == chess.WHITE else "black"
                    self.canvas.create_text(
                        x1 + 25, y1 + 25,
                        text=self.unicode_pieces[piece.symbol()],
                        font=("Arial", 32),
                        fill=text_color
                    )

    def on_square_click(self, event):
        file = event.x // 50
        rank = 7 - (event.y // 50)
        clicked_sq = chess.square(file, rank)

        if self.selected_square is None:
            piece = self.board.piece_at(clicked_sq)
            if piece and piece.color == self.board.turn:
                self.selected_square = clicked_sq
        else:
            move = chess.Move(self.selected_square, clicked_sq)
            # Handle pawn promotion to queen by default for simplicity
            if chess.Move(self.selected_square, clicked_sq, promotion=chess.QUEEN) in self.board.legal_moves:
                move = chess.Move(self.selected_square, clicked_sq, promotion=chess.QUEEN)

            if move in self.board.legal_moves:
                self.board.push(move)

            self.selected_square = None

        self.draw_board()

if __name__ == "__main__":
    root = tk.Tk()
    game = ChessGUI(root)
    root.mainloop()