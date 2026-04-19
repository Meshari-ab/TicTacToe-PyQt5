import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QGridLayout)
from PyQt5.QtCore import Qt

class TicTacToe(QWidget):
    def __init__(self):
        super().__init__()
        self.board = [[None for _ in range(3)] for _ in range (3)]
        self.current_player = "X"
        self.x_score = 0
        self.o_score = 0
        self.status_label = QLabel("Current Player: X", self)
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        for row in range(3):
            for col in range(3):
                button = QPushButton("", self)
                self.buttons[row][col] = button
                button.clicked.connect(lambda _, r=row, c=col: self.handle_click(r, c))
        self.clabel = QLabel("X score: 0", self)
        self.clabel1 = QLabel("O score: 0", self)
        self.restart_button = QPushButton("Restart", self)

        self.restart_button.clicked.connect(self.reset_game)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Tic Tac Toe")

        vbox = QVBoxLayout()
        grid = QGridLayout()
        hbox = QHBoxLayout()
        for row in range(3):
            for col in range(3):
                grid.addWidget(self.buttons[row][col], row, col)
        vbox.addWidget(self.status_label)
        hbox.addWidget(self.clabel)
        hbox.addWidget(self.clabel1)
        vbox.addLayout(hbox)
        vbox.addLayout(grid)
        vbox.addWidget(self.restart_button)
        self.setLayout(vbox)

        self.status_label.setAlignment(Qt.AlignCenter)
        self.clabel1.setAlignment(Qt.AlignRight)

        self.restart_button.setObjectName("restart_button")

        self.setStyleSheet("""
        QPushButton {
        font-size: 30px;
        color:hsl(140, 0%, 0%);
        background-color: hsl(203, 95%, 68%);
        padding: 50px 50px;
        margin: 7px;
        border-radius: 20px;
        border: 1px solid;}
        
        QPushButton:hover {
        background-color: hsl(203, 92%, 75%);}
        
        QPushButton#restart_button {
        color: hsl(140, 0%, 0%);
        background-color: hsl(23, 89%, 70%);
        font-size: 30px;
        padding: 10px;
        margin: 5px;
        font-family: calibri;
        font-weight: bold;}
        
        QPushButton#restart_button:hover {
        background-color: hsl(23, 92%, 75%);}
        
        QLabel {
        font-size: 23px;
        font-weight: bold;}
        """)

    def handle_click(self, row, col):

        if self.board[row][col] is not None:
            return
        self.board[row][col] = self.current_player
        self.buttons[row][col].setText(self.current_player)
        self.buttons[row][col].setEnabled(False)

        winner, cells = self.check_winner()
        if winner:
            self.end_round(winner, cells)
            return
        if self.check_draw():
            self.end_round(None)
            return

        self.switch_player()

    def check_winner(self):

        for r, row in enumerate(self.board):
            if row[0] == row[1] == row[2] and row[0] is not None:
                return row[0], [(r,0),(r,1),(r,2)]

        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] and self.board[0][col] is not None:
                return self.board[0][col], [(0,col),(1,col),(2,col)]

        if self.board[0][0] == self.board[1][1] == self.board[2][2] and self.board[0][0] is not None:
            return self.board[0][0], [(0,0),(1,1),(2,2)]

        if self.board[0][2] == self.board[1][1] == self.board[2][0] and self.board[0][2] is not None:
            return self.board[0][2], [(0,2),(1,1),(2,0)]
        return None, []

    def check_draw(self):

        for row in self.board:
            if None in row:
                return False
        return True

    def switch_player(self):
        if self.current_player == "X":
            self.current_player = "O"
        else:
            self.current_player = "X"
        self.status_label.setText(f"Current Player: {self.current_player}")

    def end_round(self, winner, cells=None):
        if winner:
            self.status_label.setText(f"{winner} Wins!")
            if winner == "X":
                self.x_score += 1
                self.clabel.setText(f"X score: {self.x_score}")
            else:
                self.o_score += 1
                self.clabel1.setText(f"O score: {self.o_score}")
        else:
            self.status_label.setText("Draw!")

        if cells:
            for row, col in cells:
                self.buttons[row][col].setStyleSheet("background-color: hsl(125, 94%, 64%);")

        for row in range(3):
            for col in range(3):
                self.buttons[row][col].setEnabled(False)

    def reset_game(self):
        self.board = [[None for _ in range(3)] for _ in range(3)]
        
        for row in range(3):
            for col in range(3):
                button = self.buttons[row][col]
                button.setText("")
                button.setEnabled(True)
                self.buttons[row][col].setStyleSheet("")
        self.current_player = "X"
        self.status_label.setText("Current Player: X")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    tao = TicTacToe()
    tao.show()
    sys.exit(app.exec_())

