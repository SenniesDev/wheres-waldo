from screeninfo import get_monitors
import numpy as np
import sys
from PyQt6.QtGui import QPainter, QPen
from PyQt6.QtWidgets import QMainWindow, QApplication
from PyQt6.QtCore import Qt 

#for m in get_monitors():
#    print(str(m))

class Window(QMainWindow):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        x, y, w, h = 400, 400, 400, 400
        self.setGeometry(x, y, w, h)
        self.setStyleSheet("background:transparent")
#        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.show()

    def paintEvent(self, e):
        qp = QPainter()
        qp.begin(self)
        self.drawLines(qp)
        qp.end()

    def drawLines(self, qp):
        pen = QPen(Qt.GlobalColor.red, 2, Qt.PenStyle.SolidLine)

        ax0, ay0, bx0, by0 = 40, 40, 40, 80
        qp.setPen(pen)
        qp.drawLine(ax0, ay0, bx0, by0)

        ax1, ay1, bx1, by1 = 40, 40, 80, 40
        qp.drawLine(ax1, ay1, bx1, by1)

def main():
    for m in get_monitors():
        print(f"Height = {m.height}, width = {m.width}")
    app = QApplication(sys.argv)
    window = Window()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()    