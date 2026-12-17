import sys
from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QWidget,
)

class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("数瞰商智运营系统")
        self.setFixedSize(1200, 600)

        self.init_ui()

    def init_ui(self):
        """搭建并美化登录界面"""
        # 1. 最外层背景容器（铺满整个 1200×600 窗口）
        self.login_widget = QWidget(self)
        self.login_widget.setObjectName("login_widget")
        self.login_widget.setGeometry(0, 0, 1200, 600)
        # 关键: 让纯 QWidget 支持 QSS 绘制背景
        self.login_widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        # 用 pathlib 拼出背景图的绝对路径, 防止运行目录不同导致找不到图
        bg_path = (Path(__file__).parent / "source" / "images" / "login_bg.jpg").as_posix()
        self.login_widget.setStyleSheet(f"""
            #login_widget {{
                border-image: url({bg_path});
            }}
        """)
        
        # 2. 中间的半透明圆角卡片(父控件是 login_widget)
        self.login_box = QWidget(self.login_widget)
        self.login_box.setObjectName("login_box")
        self.login_box.setGeometry(350, 100, 500, 400)
        self.login_box.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.login_box.setStyleSheet("""
            #login_box {
                background-color: rgba(220, 220, 220, 160);
                border-radius: 20px;
            }
         """)

        # 3. 卡片标题(父控件是 login_box, 坐标相对于卡片左上角)
        self.title_label = QLabel("用户登录", self.login_box)
        self.title_label.setGeometry(80, 25, 340, 55)
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet("""
            QLabel {
                font-size: 36px;
                font-size: bold;
                color: rgb(255, 85, 127);
            }
        """)

        # 输入框共同样式（粉色半透明, 点中时变白+蓝边框）
        input_style = """
            QLineEdit{
                font-size: 15px;
                border-radius: 10px;
                padding: 8px 12px;
                background-color: rgba(255, 172, 194, 180);
                border: none;
                color: #333;
            }
            QLineEdit:focus {
                border: 2px solid #4d90fe;
                background-color: white;
            }
        """
        
        # 4. 用户名输入框
        self.user_line = QLineEdit(self.login_box)
        self.user_line.setGeometry(80, 105, 340, 50)
        self.user_line.setPlaceholderText("用户名")
        self.user_line.setStyleSheet(input_style)

        # 5. 密码输入框
        self.pwd_line = QLineEdit(self.login_box)
        self.pwd_line.setGeometry(80, 180, 340, 50)
        self.pwd_line.setPlaceholderText("用户名密码")
        self.pwd_line.setEchoMode(QLineEdit.EchoMode.Password)
        self.pwd_line.setStyleSheet(input_style)

        # 6. 登录按钮
        self.login_btn = QPushButton("登录", self.login_box)
        self.login_btn.setObjectName("login_btn")
        self.login_btn.setGeometry(80, 270, 340, 55)
        self.login_btn.setStyleSheet("""
            #login_btn {
                font-size: 16px;
                font-weight: bold;
                color: white;
                background-color: rgb(85, 170, 127);
                border: none;
                border-radius: 10px;
            }
            #login_btn:hover {
                background-color: #45a049;
            }
            #login_btn:pressed {
                background-color: #3e8e41;
            }
        """)

        # 7. 绑定信号与槽 (点击按钮 或 在密码框按回车 都会登录)
        self.login_btn.clicked.connect(self.handle_login)
        self.pwd_line.returnPressed.connect(self.handle_login)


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
    app.setStyle("Fusion") # 统一跨平台控件风格
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())


