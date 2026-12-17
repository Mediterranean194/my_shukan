import sys
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
)

class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("数瞰商智运营系统")
        self.setFixedSize(1200, 600)

        # 1. 标题文字
        # setGeometry(x, y, 宽, 高) 可以一次同时设置位置和尺寸
        self.title_label = QLabel("用户登录", self)
        self.title_label.setGeometry(540, 120, 150, 40)

        # 2. 用户输入框
        self.user_line = QLineEdit(self)
        self.user_line.setGeometry(430, 180, 340, 50)
        self.user_line.setPlaceholderText("请输入用户名") # 灰色提示文字

        # 3. 密码输入框
        self.pwd_line = QLineEdit(self)
        self.pwd_line.setGeometry(430, 250, 340, 50)
        self.pwd_line.setPlaceholderText("请输入密码")
        # 输入时显示为圆点/星号，保护密码
        self.pwd_line.setEchoMode(QLineEdit.EchoMode.Password)

        # 4. 登录按钮
        self.login_btn = QPushButton("登录", self)
        self.login_btn.setGeometry(430, 330, 340, 50)

        # 5. [核心] 绑定信号与槽：按钮被点击 -> 调用 self.handle_login
        self.login_btn.clicked.connect(self.handle_login)

    def handle_login(self):
        """槽函数: 点击登录按钮后自动执行"""
        # 用 .text() 读取输入框里的文字，.strip() 去掉前后空格
        username = self.user_line.text().strip()
        password = self.pwd_line.text().strip()

        if not username or not password:
            # 弹出警告框(参数：父窗口, 标题, 内容)
            QMessageBox.warning(self, "输入错误", "请输入用户名和密码")
            return

        QMessageBox.information(self, "登录成功", f"欢迎回来, {username}! ")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())


