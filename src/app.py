# GeeksBot - IT Academic Advisor Desktop App
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTextEdit, QLineEdit, QPushButton, QLabel
from PyQt6.QtCore import Qt

class GeeksBot(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GeeksBot - IT Academic Advisor")
        self.resize(480, 600)
        self.init_ui()
        
    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # Chat area
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        layout.addWidget(self.chat_display)
        
        # Bottom controls
        input_layout = QHBoxLayout()
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Ask me about IT tracks, courses, prerequisites...")
        self.input_field.returnPressed.connect(self.send_message)
        input_layout.addWidget(self.input_field)
        
        send_btn = QPushButton("Send")
        send_btn.clicked.connect(self.send_message)
        input_layout.addWidget(send_btn)
        
        layout.addLayout(input_layout)
        
        # System greeting
        self.chat_display.append("<b>GeeksBot:</b> Hello! I'm your IT Academic Advisor. Ask me anything about Tanta University's IT curriculum, prerequisites, or tracks!")
        
    def send_message(self):
        query = self.input_field.text().strip()
        if not query:
            return
            
        self.chat_display.append(f"<br><b>You:</b> {query}")
        self.input_field.clear()
        
        response = self.get_bot_response(query.lower())
        self.chat_display.append(f"<b>GeeksBot:</b> {response}")
        
    def get_bot_response(self, query):
        if "prerequisite" in query or "pre-req" in query:
            return "Databases II requires Databases I. Software Engineering II requires Software Engineering I."
        elif "track" in query or "specialization" in query:
            return "Tanta University IT department offers tracks in Software Engineering, Network Infrastructure, and Artificial Intelligence & Data Science."
        elif "gpa" in query:
            return "A GPA of 2.0 or higher is required to graduate. To enroll in major tracks, specific course grades are checked."
        elif "hello" in query or "hi" in query:
            return "Hi there! How can I help you today with your IT studies?"
        else:
            return "Interesting question! For detailed schedules, please refer to the student portal, or rephrase your question about IT courses, prerequisites, or tracks."

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = GeeksBot()
    window.show()
    sys.exit(app.exec())
