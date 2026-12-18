import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("数瞰商智运营系统")
        self.resize(1200, 750) # 主窗口支持拖动缩放，所以用resize

        self.init_layout()

    def init_layout(self):
        """搭建三段式布局：顶部栏 + 左侧菜单 + 右侧内容"""
        # 1. QMainWindow 必须先设一个中心容器，再给它装布局
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # 2. 整体垂直布局(上 + 下)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0) # 去掉上下左右边距
        main_layout.setSpacing(0)                # 去掉控件之间的缝隙

        # 3. 顶部导航栏(绿色，固定高 75)
        self.top_widget = QWidget()
        self.top_widget.setFixedHeight(75)
        self.top_widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.top_widget.setStyleSheet("background-color: rgb(25, 169, 123);")

        top_layout = QHBoxLayout(self.top_widget)
        top_layout.setContentsMargins(20, 0, 20, 0)

        logo_label = QLabel("数瞰商智运营系统")
        logo_label.setStyleSheet("color: white; font-size: 22px; font-weight: bold;")
        top_layout.addWidget(logo_label)

        top_layout.addStretch() # 弹簧：把左右两边顶到最边缘

        welcome_label = QLabel("欢迎，管理员")
        welcome_label.setStyleSheet("color: white; font-size: 14px;")
        top_layout.addWidget(welcome_label)

        # 4. 下半部分容器(水平布局: 左 + 右)
        body_widget = QWidget()
        body_layout = QHBoxLayout(body_widget)
        body_widget.setContentsMargins(0, 0, 0, 0)
        body_layout.setSpacing(0)
        
        # 4.1 左侧菜单栏(浅灰，固定宽 180)
        self.left_widget = QWidget()
        self.left_widget.setFixedWidth(180)
        self.left_widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.left_widget.setStyleSheet("background-color: #efefef;")

        left_layout = QVBoxLayout(self.left_widget)
        left_layout.addWidget(QLabel("左侧菜单区(下步填充)"))
        left_layout.addStretch() # 把菜单内容顶在最上方

        # 4.2 右侧主内容区（白色，自动占满剩余空间）
        self.right_widget = QWidget()
        self.right_widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.right_widget.setStyleSheet("background-color: white;")

        right_layout = QVBoxLayout(self.right_widget)
        right_label = QLabel("右侧主内容区（试试鼠标拖动窗口变大变小！）")
        right_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_label.setStyleSheet("font-size: 18px; color: #555;")
        right_layout.addWidget(right_label)

         # 5. 把各区域拼装起来
        body_layout.addWidget(self.left_widget)
        body_layout.addWidget(self.right_widget)

        main_layout.addWidget(self.top_widget)
        main_layout.addWidget(body_widget)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    win = MainWindow()
    win.show()
    sys.exit(app.exec())
