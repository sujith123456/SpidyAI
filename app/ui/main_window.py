import threading

from app.speech.listener import listen
from app.speech.speaker import speak
from app.core.router import process_command
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QPushButton
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt
import sys


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("🕷️ Spidy AI")
        self.resize(700, 500)

        layout = QVBoxLayout()

        logo = QLabel()

        pixmap = QPixmap("assets/logo.png")

        logo.setPixmap(
            pixmap.scaled(
                350,
                350,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

        logo.setAlignment(Qt.AlignCenter)

        title = QLabel("SPIDY AI")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size:30px;
            color:white;
            font-weight:bold;
        """)

        self.status = QLabel("🟢 Ready")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setStyleSheet("""
            font-size:18px;
            color:#ff2d55;
        """)
        self.status.setAlignment(Qt.AlignCenter)

        self.status.setStyleSheet("""
            font-size:18px;
            color:#ff2d55;
        """)

        self.setStyleSheet("""
            background-color:#0D0D0D;
        """)

        layout.addStretch()

        layout.addWidget(logo)
        layout.addWidget(title)
        layout.addWidget(self.status)
        self.listen_button = QPushButton("🎤 Start Listening")
        self.listen_button.setEnabled(True)
        self.listen_button.clicked.connect(self.start_listening)
        layout.addWidget(self.listen_button)

        layout.addStretch()

        self.setLayout(layout)

    def start_listening(self):
        self.listen_button.setEnabled(False)
        threading.Thread(target=self.listen_task).start()
    
    
    def listen_task(self):
        self.status.setText("🎤 Listening...")
        text = listen()
        try:
            answer = process_command(text)
        except Exception:
            answer = "Sorry Partner, my AI service is temporarily unavailable."
        print(answer)

        speak(answer)
        self.status.setText("🟢 Ready")
        self.listen_button.setEnabled(True)



def run():

    app = QApplication(sys.argv)

    window = MainWindow()

    window.show()

    sys.exit(app.exec())