import sys
from pathlib import Path
import qtawesome as qta
from PySide6.QtCore import Qt, QSize
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QToolButton,
    QVBoxLayout,
    QHBoxLayout,
)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("数瞰商智运营系统")
        self.resize(1200, 750) # 主窗口支持拖动缩放，所以用resize

        self.init_layout()
        self.init_top_menu()
        self.init_left_menu()
        self.load_qss()

    def load_qss(self):
        """从外部文件加载全局样式表"""
        # __file__ 在 modules/ui_main.py，.parent.parent 回到项目根目录
        qss_path = Path(__file__).resolve().parent.parent / "source" / "style" / "style.qss"
        if qss_path.exists():
            self.setStyleSheet(qss_path.read_text(encoding="utf-8"))



    def init_layout(self):
        """搭建三段式布局：顶部栏 + 左侧菜单 + 右侧内容"""
        # 1. QMainWindow 必须先设一个中心容器，再给它装布局
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # 2. 整体垂直布局(上 + 下)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0) # 去掉上下左右边距
        main_layout.setSpacing(0)                # 去掉控件之间的缝隙

        # 1. 顶部栏
        self.top_widget = QWidget()
        self.top_widget.setObjectName("top_widget")
        self.top_widget.setFixedHeight(75)
        self.top_widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.top_layout = QHBoxLayout(self.top_widget)
        self.top_layout.setContentsMargins(20, 0, 20, 0)       


        # 2. 下半部分容器(水平布局: 左 + 右)
        body_widget = QWidget()
        body_layout = QHBoxLayout(body_widget)
        body_widget.setContentsMargins(0, 0, 0, 0)
        body_layout.setSpacing(0)
        
        # 2.1 左侧菜单区
        self.left_widget = QWidget()
        self.left_widget.setObjectName("left_widget")
        self.left_widget.setFixedWidth(180)
        self.left_widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.left_layout = QVBoxLayout(self.left_widget)
        self.left_layout.setContentsMargins(0, 5, 0, 5)
        self.left_layout.setSpacing(0)

        # 2.2 右侧主内容区()
        self.right_widget = QWidget()
        self.right_widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.right_widget.setStyleSheet("background-color: white;")

        right_layout = QVBoxLayout(self.right_widget)
        self.right_label = QLabel("欢迎来到：系统首页")
        self.right_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.right_label.setStyleSheet("font-size: 22px; color: #333;")
        
        # 5. 把各区域拼装起来
        right_layout.addWidget(self.right_label)

        body_layout.addWidget(self.left_widget)
        body_layout.addWidget(self.right_widget)

        main_layout.addWidget(self.top_widget)
        main_layout.addWidget(body_widget)

    def init_top_menu(self):
        """填充顶部 Logo 和 4 个带图标的快捷按钮"""
        logo_label = QLabel("数瞰商智运营系统")
        logo_label.setStyleSheet("color: white; font-size: 22px; font-weight: bold;")
        self.top_layout.addWidget(logo_label)

        self.top_layout.addStretch()

        top_buttons = [
            ("fa5s.home", "系统首页", lambda: self.on_menu_clicked("系统首页")),
            ("fa5s.cog", "系统设置", lambda: self.on_menu_clicked("系统设置")),
            ("fa5s.user-cog", "帐号设置", lambda: self.on_menu_clicked("帐号设置（下步做弹窗）")),
            ("fa5s.sign-out-alt", "退出登录", self.close),
        ]

        for icon_name, text, handler in top_buttons:
            btn = QToolButton()
            btn.setText(text)
            btn.setIcon(qta.icon(icon_name, color="white"))
            btn.setIconSize(QSize(24, 24))
            # 图标在上，文字在下
            btn.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
            btn.setAutoRaise(True)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(handler)
            self.top_layout.addWidget(btn)

    def init_left_menu(self):
        """用配置列表循环生成左侧 5 组导航菜单"""
        menu_groups = [
            ("商品管理", [
                ("fa5s.list", "商品列表"),
                ("fa5s.paper-plane", "商品发布"),
                ("fa5s.th", "商品分类"),
                ("fa5s.warehouse", "商品库存"),
            ]),
            ("订单管理", [
                ("fa5s.clipboard-list", "订单列表"),
                ("fa5s.truck", "物流追踪"),
                ("fa5s.file-invoice", "订单发票"),
            ]),
            ("用户管理", [
                ("fa5s.users", "用户列表"),
                ("fa5s.crown", "会员体系"),
            ]),
            ("系统管理", [
                ("fa5s.shield-alt", "权限管理"),
                ("fa5s.user-friends", "客户管理"),
                ("fa5s.bell", "日志管理"),
            ]),
            ("统计信息", [
                ("fa5s.chart-line", "销售统计"),
            ]),
        ]

        for group_title, items in menu_groups:
            # 分组小标题
            subtitle = QLabel(group_title)
            subtitle.setObjectName("left_subtitle")
            self.left_layout.addWidget(subtitle)

            # 该分组下的菜单按钮
            for icon_name, text in items:
                btn = QPushButton(qta.icon(icon_name, color="#333"), f"  {text}")
                btn.setObjectName("left_button")
                btn.setCursor(Qt.CursorShape.PointingHandCursor)
                # 注意 name=text 默认参数，把当前按钮的名字固定下来
                btn.clicked.connect(lambda checked=False, name=text: self.on_menu_clicked(name))
                self.left_layout.addWidget(btn)

        self.left_layout.addStretch()  # 底部弹簧，把所有菜单顶在上面

    def on_menu_clicked(self, name: str):
        """暂时把右侧文字改成当前点击的菜单名，测试点击是否生效"""
        self.right_label.setText(f"当前页面：{name}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    win = MainWindow()
    win.show()
    sys.exit(app.exec())
