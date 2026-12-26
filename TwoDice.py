import numpy as np
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


class TwoDiceWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.sum_counts = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Dice Rolling Distribution")
        self.setGeometry(100, 100, 780, 440)

        self.throw_button = QPushButton("Throw the Dice")
        self.throw_button.clicked.connect(self.throw_dice)
        self.restart_button = QPushButton("Start Over")
        self.restart_button.clicked.connect(self.start_over)

        self.left_die = QLabel("?")
        self.left_die.setFixedSize(90, 90)
        self.left_die.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.right_die = QLabel("?")
        self.right_die.setFixedSize(90, 90)
        self.right_die.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.info_label = QLabel("Press Throw the Dice")
        self.info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.dice_pictures = [
            QPixmap("Dice-Images/Dice-1.png").scaled(90, 90),
            QPixmap("Dice-Images/Dice-2.png").scaled(90, 90),
            QPixmap("Dice-Images/Dice-3.png").scaled(90, 90),
            QPixmap("Dice-Images/Dice-4.png").scaled(90, 90),
            QPixmap("Dice-Images/Dice-5.png").scaled(90, 90),
            QPixmap("Dice-Images/Dice-6.png").scaled(90, 90)
        ]

        
        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setMinimumSize(500, 400)
        self.ax = self.figure.add_subplot()
        self.figure.subplots_adjust(left=0.12, right=0.95, top=0.9, bottom=0.13)

        dice_layout = QHBoxLayout()
        dice_layout.addWidget(self.left_die)
        dice_layout.addWidget(self.right_die)

        controls_layout = QVBoxLayout()
        controls_layout.addWidget(self.throw_button)
        controls_layout.addWidget(self.restart_button)
        controls_layout.addLayout(dice_layout)
        controls_layout.addWidget(self.info_label)
        controls_layout.addStretch()

        main_layout = QHBoxLayout()
        main_layout.addLayout(controls_layout)
        main_layout.addWidget(self.canvas, 1)
        self.setLayout(main_layout)

        self.draw_graph()

    def throw_dice(self):
        first = np.random.randint(1, 7)     
        second = np.random.randint(1, 7)
        total = first + second

        self.left_die.setPixmap(self.dice_pictures[first - 1])
        self.right_die.setPixmap(self.dice_pictures[second - 1])
        self.sum_counts[total - 2] += 1
        self.info_label.setText(f"{first} + {second} = {total}\nThrows: {np.sum(self.sum_counts)}")
        self.draw_graph()

    def start_over(self):
        self.sum_counts = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        self.left_die.setText("?")          
        self.right_die.setText("?")
        self.info_label.setText("Press Throw the Dice")
        self.draw_graph()

    def draw_graph(self):
        self.ax.clear()
        self.ax.bar(range(2, 13), self.sum_counts, color="steelblue")
        self.ax.set_title("Dice Sum Distribution")
        self.ax.set_xlabel("Sum of Dice")
        self.ax.set_ylabel("Frequency")
        self.ax.set_xticks(range(2, 13))
        
        highest = max(self.sum_counts)
        self.ax.set_yticks(np.arange(0, highest + 2, int(highest / 8) + 1))
        self.canvas.draw()


if __name__ == "__main__":
    app = QApplication()
    window = TwoDiceWindow()
    window.show()
    app.exec()