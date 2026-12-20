from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QLineEdit,
    QPushButton,
    QMessageBox,
)


class RegDialog(QDialog):
    """顶部“帐号设置”弹出的对话框"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("帐号设置")
        self.setFixedSize(360, 200)

        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 20)
        main_layout.setSpacing(20)

        # 1. 表单布局：自动左对齐标签、右对齐输入框
        form_layout = QFormLayout()
        form_layout.setSpacing(15)

        self.user_edit = QLineEdit()
        self.user_edit.setPlaceholderText("请输入新用户名")

        self.pwd_edit = QLineEdit()
        self.pwd_edit.setPlaceholderText("请输入新密码")
        self.pwd_edit.setEchoMode(QLineEdit.EchoMode.Password)

        form_layout.addRow("用户名：", self.user_edit)
        form_layout.addRow("新密码：", self.pwd_edit)

        # 2. 底部按钮栏（弹簧把按钮推到右边）
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        self.ok_btn = QPushButton("确定")
        self.ok_btn.setFixedSize(80, 32)
        self.ok_btn.setStyleSheet("background-color: #19a97b; color: white; border: none; border-radius: 4px;")

        self.cancel_btn = QPushButton("取消")
        self.cancel_btn.setFixedSize(80, 32)

        btn_layout.addWidget(self.ok_btn)
        btn_layout.addWidget(self.cancel_btn)

        # 3. 拼装布局
        main_layout.addLayout(form_layout)
        main_layout.addStretch()
        main_layout.addLayout(btn_layout)

        # 4. 绑定事件
        self.ok_btn.clicked.connect(self.on_ok_clicked)
        self.cancel_btn.clicked.connect(self.reject)  # QDialog 自带的取消关闭方法

    def on_ok_clicked(self):
        user = self.user_edit.text().strip()
        pwd = self.pwd_edit.text().strip()

        if not user or not pwd:
            QMessageBox.warning(self, "提醒", "用户名或密码不能为空！")
            return

        QMessageBox.information(self, "保存成功", f"已更新账号：{user}")
        self.accept()  # 通知主窗口“用户点了确定”并关闭弹窗
